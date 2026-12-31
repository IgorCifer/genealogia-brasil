#!/usr/bin/env python3
"""Procura vários sobrenomes de uma vez em livros e índices já em texto.

Ignora acento e maiúscula, junta letra separada ("M A R I A"), junta palavra
partida no fim da linha e mostra a página do PDF e o trecho.

Uso:
  python3 buscar_texto.py livro.txt Jatobá "Bento Curió"
  python3 buscar_texto.py livros/*.txt --lista sobrenomes.txt --grafias
  python3 buscar_texto.py minha-familia/livros/ Jatobá       todos os .txt da pasta e das de dentro
  python3 buscar_texto.py livro.txt --regex 'curi[oó].{0,40}jatob'

O texto vem de pdf_texto.py, que separa as páginas. Achou? Abra a imagem da
página antes de usar: a leitura automática troca letra e data.
"""
import argparse
import glob
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from grafias import LETRAS, expressao  # noqa: E402


EXTENSOES = (".txt", ".md", ".tsv", ".csv")


def ler_texto(caminho):
    """O texto de um arquivo, em UTF-8 ou nas letras do Windows, que o Excel e o Bloco de Notas às vezes usam."""
    dados = Path(caminho).read_bytes()
    try:
        texto = dados.decode("utf-16" if dados[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")
    except UnicodeDecodeError:
        texto = dados.decode("utf-8-sig", errors="replace")
        perdidas = texto.count("\ufffd")
        # Mais letra perdida do que acento certo: não é UTF-8. Um UTF-8 com um pedaço estragado fica como está
        if perdidas > sum(c > "\x7f" for c in texto) - perdidas:
            texto = dados.decode("cp1252", errors="replace")
    return texto.replace("\r\n", "\n").replace("\r", "\n")


def limpar(texto):
    texto = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", texto)  # palavra partida
    # letras separadas por um espaço só; dois espaços continuam separando palavras
    texto = re.sub(r"(?<!\w)(?:\w ){3,}\w(?!\w)", lambda m: m.group().replace(" ", ""), texto)
    if not texto.isascii():
        texto = "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c)).translate(LETRAS)
    return re.sub(r"\s+", " ", texto).lower()


def paginas(texto):
    """Páginas separadas por \\f, ou por linhas "=== p12"."""
    if re.search(r"(?m)^=== p\d+\r?$", texto):
        partes = re.split(r"(?m)^=== p(\d+)\r?\n", texto)
        return [(int(n), t) for n, t in zip(partes[1::2], partes[2::2])]
    return list(enumerate(texto.split("\f"), 1))


def sem_marca(texto):
    return "".join(c for c in unicodedata.normalize("NFD", texto) if not unicodedata.combining(c)).lower()


def limpar_regex(padrao):
    """Remove acentos e deixa minúscula preservando escapes como \\s, \\d e \\w."""
    saida, i = [], 0
    classe, longas = None, []  # dentro de [...]: onde ela começou, e as letras que valem duas (ß vale ss)
    while i < len(padrao):
        if padrao[i] == "\\" and i + 1 < len(padrao):
            saida.append(padrao[i: i + 2])
            i += 2
            continue
        letra = sem_marca(padrao[i])
        nova = letra.translate(LETRAS)
        if classe is None:
            saida.append(nova if len(nova) < 2 else f"(?:{nova})")  # em grupo, para "ß?" valer pelas duas letras
            if letra == "[":
                classe, longas = len(saida) - 1, []
                if padrao[i + 1: i + 2] == "^":
                    saida.append("^")
                    i += 1
                if padrao[i + 1: i + 2] == "]":  # o "]" logo no começo é letra, não o fim
                    saida.append("]")
                    i += 1
        elif letra == "]":
            saida.append(letra)
            dentro = saida[classe:]
            if longas and dentro[1] == "^":  # [^ß] recusa os dois S de "ss": no texto limpo, Weiß e Weiss são iguais
                fora = "".join(f"(?!{x})(?<!{x[0]}(?={x[1]}))" for x in longas)
                saida[classe:] = [f"(?:{fora}{''.join(dentro)})"]
            elif longas:  # [ß] sozinho vale só "ss"; [ßs] vale "ss" ou "s"
                so_longas = len(dentro) == len(longas) + 2
                saida[classe:] = [f"(?:{'|'.join(longas if so_longas else longas + [''.join(dentro)])})"]
            classe = None
        elif len(nova) > 1:
            longas.append(nova)
            saida.append(letra)  # fica na classe só para ela não se esvaziar: o texto limpo não tem mais essa letra
        else:
            saida.append(nova)
        i += 1
    return "".join(saida)


def procurar(texto, padroes, antes=80, depois=130):
    """Devolve {termo: [(página, trecho)]}."""
    achados = {termo: [] for termo in padroes}
    for numero, corpo in paginas(texto):
        corpo = limpar(corpo)
        for termo, padrao in padroes.items():
            for m in padrao.finditer(corpo):
                achados[termo].append((numero, corpo[max(0, m.start() - antes): m.end() + depois]))
    return achados


def da_pasta(pedido):
    """Os textos de uma pasta ("livros/") ou de um padrão ("livros/*.txt"), que o Windows entrega sem abrir. None se não é nenhum dos dois."""
    tem_barra = "/" in pedido or "\\" in pedido or pedido in (".", "..")
    if tem_barra and Path(pedido).is_dir():
        return sorted(str(p) for p in Path(pedido).rglob("*") if p.suffix.lower() == ".txt" and p.is_file())
    if re.search(r"[*?]", pedido) and pedido.lower().endswith(EXTENSOES) and not Path(pedido).is_file():
        return sorted(p for p in glob.glob(pedido, recursive=True) if Path(p).is_file())
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("arquivos_e_nomes", nargs="+", help="arquivos .txt, ou uma pasta com barra no fim, e nomes a procurar")
    ap.add_argument("--lista", help="arquivo com um nome por linha")
    ap.add_argument("--grafias", action="store_true", help="aceita as grafias antigas de cada nome")
    ap.add_argument("--regex", action="append", default=[], help="expressão regular, sem acento")
    ap.add_argument("--max", type=int, default=8, help="trechos por nome e arquivo (padrão: 8)")
    args = ap.parse_args()

    arquivos, nomes = [], []
    for a in args.arquivos_e_nomes:
        varios = da_pasta(a)
        if varios is not None:
            if not varios:
                ap.error(f"não há texto em {a}. PDF e foto precisam virar texto antes: veja pdf_texto.py")
            arquivos += varios
        elif a.lower().endswith(EXTENSOES):
            if not Path(a).is_file():
                ap.error(f"não achei o arquivo: {a}")
            arquivos.append(a)
        else:
            nomes.append(a)
    if args.lista:
        arquivos = [a for a in arquivos if Path(a).resolve() != Path(args.lista).resolve()]
        nomes += [x.strip() for x in ler_texto(args.lista).split("\n") if x.strip() and not x.startswith("#")]
    arquivos = list({Path(a).resolve(): a for a in reversed(arquivos)}.values())[::-1]  # o mesmo livro, pedido de dois jeitos, conta uma vez
    if not arquivos or not (nomes or args.regex):
        ap.error("diga ao menos um arquivo de texto (.txt, .md, .tsv ou .csv) e um nome")

    padroes = {}
    for nome in nomes:
        palavras = [expressao(p) if args.grafias else re.escape(limpar(p)) for p in nome.split()]
        padroes[nome] = re.compile(r"(?<!\w)" + r"\s+(?:d[aeo]s?\s+)?".join(palavras) + r"(?!\w)")
    for r in args.regex:
        padroes[r] = re.compile(limpar_regex(r), re.I)

    for arquivo in arquivos:
        texto = ler_texto(arquivo)
        letras = len(re.sub(r"\s", "", texto))
        print(f"\n=== {arquivo}: {len(paginas(texto))} páginas, {letras} letras")
        if letras < 50 * len(paginas(texto)):
            print("  AVISO: quase sem texto. É foto? Rode pdf_texto.py com --ocr. Zero aqui não diz nada.")
        for termo, lista in procurar(texto, padroes).items():
            print(f"  {termo}: {len(lista)}")
            for numero, trecho in lista[: args.max]:
                print(f"    p. {numero}: ...{trecho}...")
            if len(lista) > args.max:
                print(f"    e mais {len(lista) - args.max} (use --max)")


if __name__ == "__main__":
    from saida import acentos
    acentos()
    main()
