# Como contribuir

Toda ajuda vale: arquivo, livro, jornal ou índice que você usou, método novo, guia de um estado, erro num texto, script.

**Descobriu algo que não está na [lista](fontes/lista.md) nem nos [caminhos](metodos/01-caminhos.md)? É para entrar.** Pode ser curto, mas explique: quem lê não viu a sua pesquisa.

Para saber se já está, escreva a ideia com as suas palavras: `python3 ferramentas/caminhos.py "óbito sem data"`.

## A regra de ouro
**Nenhum dado de família.** Nem da sua, nem de outra, nem de gente que morreu há 200 anos. Sem nome, código de ficha, link de registro, foto de documento, matrícula de certidão. Exemplo é sempre inventado, e tem que parecer inventado: por aqui usamos árvores e passarinhos (Bento Jatobá, Rita Curió).

Isso vale também para issue, comentário e imagem. O que entra no GitHub fica no histórico.

## O que mais falta
1. **Guia do seu estado.** Copie [fontes/MODELO-ESTADO.md](fontes/MODELO-ESTADO.md), ou complete os guias já abertos com buscas de controle. Dois arquivos testados valem mais que vinte links copiados.
2. **Testes práticos em [povos indígenas](metodos/20-povos-indigenas.md)** (aldeamentos, missões e acervo do antigo SPI).
3. **Testes práticos em [imigrantes](metodos/11-imigrantes.md)** da Itália, Alemanha, Japão, Líbano, Síria, Polônia e Ucrânia.
4. **Índices de outros arquivos** no formato de `ferramentas/indice_apeb.py`.

## Explique a sua sugestão
Só o título não dá para usar. Conte, em poucas frases:
- **o que é** e **para que serve**;
- **como fazer**, passo a passo, com o endereço e o nome do botão;
- **um exemplo** inventado;
- **o que você testou** e o que voltou, ou "não testei";
- **quando engana** ou não funciona.

## Fez um fork?
Não esqueça da volta. O que você melhorou e serve para qualquer família vem para cá em pull request, mesmo que seja pequeno: uma fonte, um link consertado, uma linha num guia. Se ficar só no seu fork, ninguém mais acha.

- Um assunto por pull request, num ramo tirado da `main` daqui. Assim o que é só seu não vem junto.
- O que é gosto seu pode ficar no fork.
- Fork de repositório público é público. Não suba `minha-familia/`.
- Use "Sync fork" de vez em quando para receber o que os outros mandaram.

## Onde cada coisa entra

| Novidade | Lugar |
|---|---|
| Arquivo ou base de um estado | o guia do estado, em `fontes/` |
| Livro, tese, almanaque, jornal, índice | [fontes/lista.md](fontes/lista.md) |
| Fonte do país todo | [fontes/nacional.md](fontes/nacional.md) |
| Jeito de procurar | [metodos/01-caminhos.md](metodos/01-caminhos.md), com o próximo número |
| Jeito de ler, provar ou organizar | o guia do assunto, em `metodos/` |

## Como mandar

Pelo Claude, que é o mais fácil: ele percebe o que é novo durante a conversa e pergunta se pode mandar. Quer adiantar? Diga "manda o que a gente descobriu para o repositório". Ele tira o que é da família, mostra o texto e abre o pull request com o seu sim.

Sem saber git:
1. Abra uma [issue](https://github.com/jotage0410/genealogia-brasil/issues/new/choose) e preencha o formulário. Já ajuda.
2. Ou abra o arquivo aqui no site, clique no lápis e proponha a mudança. O GitHub cria a cópia e o pull request.

Com git:
1. Faça um fork e um ramo.
2. Mude uma coisa por pull request.
3. Rode a conferência e os testes:

```bash
python3 ferramentas/confere.py
```

```bash
python3 -m unittest discover -s testes -p "teste_*.py"
```

4. Abra o pull request **para `jotage0410/genealogia-brasil`**, não para o seu fork, e preencha a lista.

## Como é aprovado
Ninguém escreve direto na `main`. Cada pull request passa pela conferência automática e precisa da aprovação de quem mantém o projeto. Pode demorar uns dias.

O que ajuda a aprovar:
- **Diga o que testou e quando.** "Procurei um nome que sei que está lá e voltou" vale ouro.
- **Marque o que só leu.** "Está na página oficial, não testei" é ótimo.
- Fato com fonte. Lei e regra com link e data.
- Texto em português simples, curto, para quem nunca usou um arquivo.

O que não entra:
- jeito de furar bloqueio, código de verificação ou limite de site;
- raspagem ou download em massa;
- pesquisa de gente viva;
- propaganda de serviço pago.

## Licença
Ao contribuir, você concorda que o texto e o código fiquem sob a licença [MIT](LICENSE).

## Obrigado
Este projeto cresceu porque muita gente parou a própria pesquisa para contar o que aprendeu. A todo mundo: obrigado.

E obrigado a [jotage0410](https://github.com/jotage0410), que criou o projeto e transforma as issues em guia.

### Quem mais mandou
<a href="https://github.com/jotage0410/genealogia-brasil/tree/contribuidores"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/jotage0410/genealogia-brasil/contribuidores/escuro.svg"><img src="https://raw.githubusercontent.com/jotage0410/genealogia-brasil/contribuidores/claro.svg" width="860" alt="Painel com o total de pull requests aceitos, de pessoas e de issues resolvidas, e quem mais mandou. Toque para ver em texto."></picture></a>

O painel se atualiza sozinho a cada pull request aceito, em poucos minutos. **[Ver em texto, com todo mundo que já ajudou](https://github.com/jotage0410/genealogia-brasil/tree/contribuidores)**.

A conta mede quantidade, não valor. Uma dica só, no lugar certo, pode ser a que acha o avô de alguém.

### Contribuições que marcaram o projeto
Uma escolha, em ordem de chegada. Entraram as que abriram um assunto novo, viraram base para outras ou protegeram a família de quem usa.

- [#7](https://github.com/jotage0410/genealogia-brasil/pull/7), de [brunodalarosa](https://github.com/brunodalarosa): o primeiro guia de estado mandado por alguém de fora, o do Paraná.
- [#23](https://github.com/jotage0410/genealogia-brasil/pull/23), de [cassianoliveira](https://github.com/cassianoliveira): os processos da Inquisição, que às vezes são o único papel de uma família do Nordeste.
- [#27](https://github.com/jotage0410/genealogia-brasil/pull/27), de [brunomartinsmv](https://github.com/brunomartinsmv): GEDCOM, auditoria da árvore, impressão em PDF, cinco estados e dois guias de método.
- [#110](https://github.com/jotage0410/genealogia-brasil/pull/110), de [virgiliojr94](https://github.com/virgiliojr94): quando a pessoa trava, andar para os lados, pelos irmãos, tios e cunhados.
- [#115](https://github.com/jotage0410/genealogia-brasil/pull/115), de [araujogbs](https://github.com/araujogbs): como medir o que vale uma ficha pronta da árvore coletiva, antes de copiar.
- [#278](https://github.com/jotage0410/genealogia-brasil/pull/278), de [t1zzo](https://github.com/t1zzo): de que município era um lugar em cada ano, para procurar no cartório certo.
- [#285](https://github.com/jotage0410/genealogia-brasil/pull/285), de [viniciusdsandrade](https://github.com/viniciusdsandrade): quem nasceu "entre 1900 e 1950" pode estar vivo, e não sai mais na página.
- [#465](https://github.com/jotage0410/genealogia-brasil/pull/465), de [knorrium](https://github.com/knorrium): a árvore de um lado só, ou a família de um meio-irmão.
- [#658](https://github.com/jotage0410/genealogia-brasil/pull/658), de [davimaciel1](https://github.com/davimaciel1): o casamento entre primos, que antes repetia galhos inteiros da árvore.

Faltou o seu nome no painel, ou prefere não aparecer? Abra uma issue, ou mude [contribuidores.json](.github/contribuidores.json).
