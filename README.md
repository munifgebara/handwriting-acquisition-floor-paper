# Transfer, Equivalence, or Neither?

Fonte LaTeX do artigo *"Transfer, Equivalence, or Neither? A Task-Level Replication of a
Pen-Dynamics Image Encoding Across Six Handwriting Corpora"*, a caminho da **Applied Sciences**
(MDPI), Special Issue *Statistics in Data Science: Latest Methods and Applications*.

Este repositorio e **privado** e esta sincronizado com o Overleaf, que e onde a prosa se edita a
varias maos. O estudo que produz os numeros vive noutro lugar: `PDM2`, o repositorio de pesquisa
(codigo, protocolos por base, rodadas). Aqui so entra o que o LaTeX precisa.

## Tres documentos, e qual deles e o destino

| arquivo | destino | formato |
|---|---|---|
| `main-transfer.tex` | **Applied Sciences** (MDPI), SI *Statistics in Data Science* --- **e este que vai** | formato livre, coluna unica, 26 paginas |
| `main-mdpi.tex` | a mesma SI, enquadramento anterior (o piso de aquisicao como manchete) | formato livre, coluna unica, 16 paginas |
| `main.tex` | ICML (conferencia), dormente | folha do ICML, corpo em 8 paginas, duas colunas |

No Overleaf, **defina `main-transfer.tex` como documento principal.** Ele traz o bloco de autores
dentro, de modo que o PDF que todos veem ja mostra os nomes; o `main-authors.tex`, que existia para
isso, serve so ao documento do ICML.

```powershell
pdflatex main-transfer; bibtex main-transfer; pdflatex main-transfer; pdflatex main-transfer
```

## O documento novo, e por que ele existe

Desde 28/11/2026 o destino de verdade e o `main-transfer.tex`. O `main-mdpi.tex` abre pelo piso de
aquisicao; este abre pela **pergunta de transferencia** e mantem o piso como instrumento. O eixo:

| peca | conteudo |
|---|---|
| contexto | o artigo do VISAPP 2027 esta aceito, revisado, registrado e vai ser apresentado |
| lacuna | outras bases **no mesmo formato de arquivo** carregam o resultado? |
| hipotese | carregam onde a tarefa fixa a figura, e sao **equivalentes** ao traco nu onde a forma carrega o rotulo |
| metodo | a estatistica que separa transferencia, equivalencia e falta de potencia, com a **tarefa** como unidade: 30 fatias em 6 coortes |

As duas hipoteses registradas dessa camada **falharam** (adendo I do protocolo, commitado antes de
qualquer numero), e o artigo e escrito em torno disso. O corpo esta em arquivos de secao proprios
(`sec-introduction`, `sec-corpora`, `sec-experiments`, `sec-results`, `sec-statistics`,
`sec-discussion`, `sec-conclusions`); `sec-encoding`, `sec-protocol` e `sec-backmatter` foram
reaproveitados sem reescrita da revisao celula a celula de 21-22/11.

Uma escolha de estrutura que nao e descuido: **"Statistical analysis" e secao propria, entre
Results e Discussion**, e os Resultados sao deliberadamente descritivos, sem nenhuma inferencia.
Para esta SI o plano e o rastro que o datam sao a contribuicao, e nao um preliminar dela.

Nada do enquadramento antigo foi apagado: `main-mdpi.tex` e `main.tex` continuam compilando.

## O que a revista ja recebeu: nada

O titulo e o resumo nunca sairam. O pacote de 25/11 trazia os do enquadramento anterior e ficou na
caixa de saida, de modo que **nao houve nada a retratar** --- foi substituido, nao corrigido. O
pacote atual (titulo, resumo de 225 palavras, palavras-chave, e a carta para o editor convidado
escrever a editora de secao) sai do `scripts/x7_editor_package.py` no repositorio de pesquisa, que
se recusa a rodar se qualquer um dos tres divergir do `main-transfer.tex`.

## O que difere entre os tres

Os tres compartilham `tables/`, `figures/` e `main.bib`, e **nenhum numero difere entre eles**. Ha
duas diferencas de conteudo, as duas deliberadas.

A camada **entre coortes** (adendo H --- agregacao por efeitos aleatorios com intervalo de
Hartung-Knapp, heterogeneidade, o moderador, a familia de Holm das seis coortes, a potencia por
coorte e as componentes de variancia) esta no `main-transfer.tex` e no `main-mdpi.tex`, com as
tabelas `across.tex` e `pooled.tex`, e **nao** esta no `main.tex`: o corpo do ICML fecha em oito
paginas sem folga nenhuma e nao cabe la sem um corte equivalente. O `main.tex` recebeu apenas o
numero que mudou --- o Holm do Zhu passou de 0,018 para 0,031, corrigido na familia das seis.

A camada **por tarefa** (adendo I --- as trinta fatias, a equivalencia contra margem declarada, a
permutacao restrita dentro de coorte e as componentes de variancia em dois niveis) esta so no
`main-transfer.tex`, com as tabelas `tasklevel.tex` e `taskpooled.tex`.

Se o destino do ICML voltar a valer, a cirurgia de pagina e o primeiro trabalho. O que muda entre
conferencia e revista e a estrutura, que a revista fixa (Introduction, Materials and Methods,
Results, Discussion, Conclusions), o resumo, que a revista limita a cerca de 200 palavras contra o
resumo longo da versao do ICML, e o back matter obrigatorio.

A versao MDPI **nao usa o template da revista**, de proposito: a licenca do template diz que ele
"cannot be used for posting online on preprint servers or other websites", e este fonte vive num
repositorio sincronizado com um servico online. A revista aceita *free format submission* -- "We do
not have strict formatting requirements, but all manuscripts must contain the required sections" --
e todas as secoes exigidas estao la, na ordem dela. Na revisao, quando pedirem o template, troca-se.

## As duas compilacoes do documento do ICML

Isto vale so para o `main.tex`, que esta dormente. `main.tex` e o unico fonte.
`main-authors.tex` define `\PDMIDENTIFIED` e o le, o que troca `\usepackage{icml2026}` por
`\usepackage[preprint]{icml2026}`: o bloco de autores aparece, o agradecimento entra e o rodape diz
`Draft of <data> -- not submitted`, sem afirmar nada sobre aceite. Sem essa opcao a propria folha do
ICML substitui os nomes por "Anonymous Authors" e as filiacoes por "Anonymous Institution" --
nenhum nome e composto no PDF anonimo, de modo que nao ha duas versoes do texto para manter em
sincronia.

| arquivo | o que e | quando se usa |
|---|---|---|
| `main.tex` | build **cego**, sem autores | e este que se submeteria ao ICML |
| `main-authors.tex` | build identificado | para ler e revisar entre nos |

```powershell
pdflatex main-authors; bibtex main-authors; pdflatex main-authors; pdflatex main-authors
```

## As tabelas e a figura sao geradas -- nao editar a mao

As onze tabelas em `tables/` e `figures/examples.png` saem de `runs/` no repositorio de pesquisa,
pelos scripts `x3_paper_tables.py` e `x6_paper_figure.py`. Nada aqui calcula metrica, e e assim de
proposito: nenhum numero do texto pode divergir da rodada que o produziu.

Cada tabela abre com um aviso de quatro linhas dizendo isso. Vale repetir aqui porque no Overleaf o
aviso e facil de ignorar: **um numero ajeitado a mao numa tabela e perdido na proxima
regeneracao**, e ate la deixa de corresponder a rodada. Para mudar um numero, muda-se a rodada ou o
gerador.

**Uma excecao, e ela e uma pendencia:** a tabela `tab:tasks` esta escrita a mao dentro do
`sec-corpora.tex`, com um `TODO(generator)` ao lado. As contagens foram conferidas em 28/11/2026,
mas tanto ela quanto o funil de triagem (27 candidatas, 19 recusadas, 8 obtidas, 7 do formato, 6
com desenlace por participante) deviam sair do `x3_paper_tables.py` como as outras onze. Enquanto
nao sairem, sao os unicos numeros do artigo que nao vem direto de `runs/`.

A prosa das secoes e a bibliografia, essas sim, editam-se livremente aqui e no Overleaf.

## Regenerar

Do repositorio de pesquisa, com este repositorio ao lado:

```powershell
.venv\Scripts\python scripts\x3_paper_tables.py
```

```powershell
.venv\Scripts\python scripts\x6_paper_figure.py
```

Os geradores escrevem direto aqui. Procuram, nesta ordem: a variavel `PDM2_PAPER_DIR`, a pasta irma
`handwriting-acquisition-floor-paper`, e por fim um `paper/` dentro do proprio repositorio de
pesquisa.

## Fluxo com o Overleaf

A sincronizacao e **manual**, nao continua: *Pull from GitHub* traz o que foi regenerado aqui,
*Push to GitHub* devolve o que foi editado la. Se os dois lados mexerem no mesmo arquivo, a
reconciliacao e na mao -- na pratica, convem regenerar e dar push **antes** de uma rodada de edicao
no Overleaf, nao durante. Se o conflito cair num arquivo de `tables/`, a versao certa e sempre a
que veio do gerador.

## O que falta confirmar no texto

Os dois numeros de financiamento **ja estao preenchidos**, trazidos do camera-ready do VISAPP 2027
em 24/11/2026: o processo do PDSE (`88881.266133/2026-01`) e o projeto do Angel
(`PID2025-169751OB-I00`, Spanish State Research Agency). O que sobra e a **autoria deste estudo**,
cuja lista e ordem vieram daquele artigo e ainda precisam ser confirmadas; esta marcada no
`main-transfer.tex` com `[AUTHOR VERIFICATION REQUIRED]`.

No `sec-backmatter.tex` restam outros tres marcadores, todos de coisas que so os autores podem
afirmar: os papeis CRediT, a redacao de etica para analise secundaria de bases publicas e a rota de
acesso de cada coorte. Ha ainda uma nota junto ao financiamento: agencias espanholas costumam
exigir formula propria de agradecimento, que pode incluir o identificador
`MICIU/AEI/10.13039/501100011033` --- vale conferir com a AEI.

## Como o artigo anterior e citado

O short paper do VISAPP 2027 entra em terceira pessoa, com a autoria real. A Applied Sciences tem
revisao **simples-cega**, de modo que isso nao impoe nada; a forma de terceira pessoa ficou porque
ja estava escrita assim para o duplo-cego do ICML, que a permite para trabalho anterior.

## Antes de tornar publico

`figures/examples.png` **esta versionado aqui**, ao contrario do que acontecia quando o artigo
morava dentro do repositorio de pesquisa: sem ele o documento nao compila no Overleaf. Mas a figura
traz tracos de gravacoes das bases, que nao sao nossas para redistribuir, e por isso este
repositorio fica privado.

E nao basta apaga-la num commit novo: ela entrou em `a25682b` e esta nos **ultimos 9 dos 26
commits**, de modo que num repositorio publico o blob continuaria acessivel pelo SHA. Abrir *este*
repositorio exigiria reescrever o historico e dar force-push --- e aqui o historico e o registro
datado que sustenta o pre-registro dos adendos. O caminho sem perda e um espelho publico separado,
sem a figura, deixando este privado e sincronizado com o Overleaf.

Enquanto o artigo nao estiver submetido, um repositorio publico com este titulo tambem identifica
os autores. Para a Applied Sciences isso nao pesa, por ser simples-cega; pesaria se o destino do
ICML voltar a valer.
