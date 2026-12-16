# Do Pen-Dynamics Image Encodings Transfer Across Handwriting Corpora?

Fonte LaTeX do artigo *"Do Pen-Dynamics Image Encodings Transfer Across Handwriting Corpora? A
Replication Study Using Diverse Handwriting Datasets"* --- titulo acertado com os coautores em
01/12/2026 ---, a caminho da **Applied Sciences**
(MDPI), Special Issue *Statistics in Data Science: Latest Methods and Applications*.

Este repositorio e **privado** e esta sincronizado com o Overleaf, que e onde a prosa se edita a
varias maos. O estudo que produz os numeros vive noutro lugar: `PDM2`, o repositorio de pesquisa
(codigo, protocolos por base, rodadas). Aqui so entra o que o LaTeX precisa.

## Um documento, e o recorte de 16/12/2026

`main-transfer.tex` e o documento. No Overleaf, **defina-o como documento principal**; ele traz o
bloco de autores dentro, de modo que o PDF que todos veem ja mostra os nomes.

Em 16/12/2026 o artigo foi estreitado a **uma pergunta**: se a codificacao dinamica melhora sobre a
imagem estatica sob o mesmo descritor, e o quanto chega das features handcrafted. Sairam o piso de
aquisicao, a camada de tarefas, os dois descritores congelados (ResNet18 e DINOv2) e as duas fases
exploratorias. Com o piso fora, `main-restricted.tex` deixou de ter razao de existir e foi removido;
o estado anterior esta na tag **`full-study-2026-12-16`**, nos dois repositorios, e
`git checkout full-study-2026-12-16 -- .` traz tudo de volta.

O interruptor `\iffloor` continua no preambulo, em `\floorfalse`, **so porque as tabelas geradas
ainda o citam nas legendas**. Ele nao e mais opcao de build: ha um documento so. Remove-lo faz parte
de regenerar as tabelas para o escopo atual.

```powershell
latexmk -pdf main-transfer.tex
```

### Os GAPs

O rascunho carrega marcadores **`\gap{...}`**, que aparecem no PDF em caixa vermelha. Cada um nomeia
trabalho declarado e ainda nao feito, para o texto nunca sugerir um numero que nao tem. **Todo `\gap`
tem de sumir antes da submissao**; `grep -c 'gap{' sec-*.tex` conta quantos faltam.

Em 16/12/2026 sobraram **dois**. Fecharam-se: os controles de mecanismo na sub-coorte limpa e em
particoes de confirmacao (adendo O --- **H26 falhou**, e com ela a explicacao do efeito); a
releitura de equivalencia pelo bootstrap para as duas estimandas (adendos N e P1, tabela
`tables/equivalence.tex`); a coluna de tamanho amostral, agora emitida pelo gerador; e o teste da
propriedade de tarefa dentro das bases (adendo P2 --- nao era preciso rodar nada, a permutacao
restrita ja registrada e exatamente esse teste, e ela falhou com p = 0,391).

Os dois que restam sao decisoes de coautor, nao rodadas: estreitar o gerador de tabelas, que e uma
escolha sobre o que o artigo mostra, e a secao de explicabilidade, cuja afirmacao ainda nao foi
combinada.

Sete tabelas em `tables/` ainda trazem coluna de backbone ou linguagem de piso nas legendas, que o
texto coloca fora do escopo: elas relatam mais do que o artigo afirma. Nenhum numero nelas esta
errado. `scripts/x3_paper_tables.py` precisa ser estreitado e as tabelas regeradas, e o
`\newif\iffloor` do preambulo sai junto, porque so existe para essas legendas.

Em 30/11/2026 saiu daqui tudo o que nao entra no build: `main.tex` e `main-authors.tex` (os dois
builds do ICML, cego e identificado), `main-mdpi.tex` (o enquadramento anterior, que abria pelo piso
de aquisicao) e os cinco arquivos da folha do ICML. **Nada disso esta perdido**: o historico do git
guarda tudo.

## O eixo do artigo

| peca | conteudo |
|---|---|
| contexto | o artigo do VISAPP 2027 esta aceito, revisado, registrado e vai ser apresentado |
| lacuna | outras bases **no mesmo formato de arquivo** carregam o resultado? |
| hipotese | carregam onde a tarefa fixa a figura, e sao **equivalentes** ao traco nu onde a forma carrega o rotulo |
| metodo | a estatistica que separa transferencia, equivalencia e falta de potencia, com a **tarefa** como unidade: 30 fatias em 6 coortes |

As duas hipoteses registradas da ultima camada **falharam** (adendo I do protocolo, commitado antes
de qualquer numero), e o artigo e escrito em torno disso.

Uma escolha de estrutura que nao e descuido: **"Statistical analysis" e secao propria, entre
Results e Discussion**, e os Resultados sao deliberadamente descritivos, sem nenhuma inferencia.
Para esta SI o plano e o rastro que o datam sao a contribuicao, e nao um preliminar dela.

O short paper do VISAPP 2027 e citado em terceira pessoa, com a autoria real. A Applied Sciences
tem revisao simples-cega, de modo que isso nao impoe nada.

## O que a revista ja recebeu: um resumo provisorio

Em **30/11/2026** saiu um e-mail ao Angel pedindo que encaminhasse ao editor convidado o titulo e um
**resumo provisorio** --- o que descreve a pergunta, as bases, o criterio de triagem e a unidade de
analise, **sem uma unica magnitude**. O texto exato do que saiu esta em `docs/outbox/email-angel.txt`
no repositorio de pesquisa. O pacote de 25/11, do enquadramento anterior, nunca saiu: foi
substituido, nao corrigido, e nao houve o que retratar.

O resumo **final**, com os numeros, vai com o manuscrito --- foi assim que o provisorio se anunciou.
O que o editor leu nao pode mudar de sentido: a pergunta, as seis bases, as trinta fatias e o piso
de aquisicao ja estao declarados a terceiros.

O pacote (titulo, resumo, palavras-chave e a carta para o editor convidado escrever a editora de
secao) sai do `scripts/x10_editor_package.py` no repositorio de pesquisa, que se recusa a rodar se
qualquer um dos tres divergir do `main-transfer.tex`. **Hoje ele se recusa**, de proposito: o resumo
do manuscrito foi reescrito em 01/12 para 202 palavras com os resultados dentro, e o pacote ainda
carrega o provisorio de 225 que foi enviado. Atualizar o pacote e decisao de quem for reenviar.

## As tabelas e a figura sao geradas -- nao editar a mao

As vinte e uma tabelas de `tables/` e `figures/examples.png` saem do repositorio de pesquisa, pelos
scripts `x3_paper_tables.py` e `x6_paper_figure.py`. Nada aqui calcula metrica, e e assim de
proposito: nenhum numero do texto pode divergir da rodada que o produziu. Vinte tabelas vem de
`runs/`; o funil de triagem vem de `protocols/screening.csv`, que e uma linha por base candidata com
o motivo ao lado, porque ali nao ha rodada a fazer --- a entrada e a leitura dos depositos alheios.

Cada tabela abre com um aviso de quatro linhas dizendo isso. Vale repetir aqui porque no Overleaf o
aviso e facil de ignorar: **um numero ajeitado a mao numa tabela e perdido na proxima
regeneracao**, e ate la deixa de corresponder a rodada. Para mudar um numero, muda-se a rodada ou o
gerador.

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

Os builds fecham sem erro e sem referencia indefinida: `main-transfer.tex` em **32 paginas**, com
tres caixas de margem estouradas (26, 13 e 9 pt), e `main-restricted.tex` em **30**, com duas (a de
26 pt e da tabela que so o documento com piso tem). As cinco paginas a mais em relacao a 15/12 sao
os adendos J, K e L, que entraram no texto em 15/12/2026: a tabela do descritor DINOv2
(`tab:backbone`), a tabela da fase exploratoria (`tab:training`), a subsecao de resultados de cada
uma, a subsecao estatistica que aplica H18--H21 e a subsecao da discussao que responde as tres
objecoes. As duas tabelas novas foram conferidas contra o log e nao estouram margem.

Falta ainda, e e a maior pendencia do texto: a palavra-chave *explainable machine learning* esta
fixada com os coautores, e **nao ha nada de explicabilidade nos onze `.tex`**. Ou a secao se escreve,
ou a palavra-chave sai --- e ela e decisao tomada, entao a secao se escreve.

## Antes de tornar publico

`figures/examples.png` **esta versionado aqui**: sem ele o documento nao compila no Overleaf. Mas a
figura traz tracos de gravacoes das bases, que nao sao nossas para redistribuir, e por isso este
repositorio fica privado.

E nao basta apaga-la num commit novo: ela entrou em `a25682b` e esta no historico desde entao, de
modo que num repositorio publico o blob continuaria acessivel pelo SHA. Abrir *este* repositorio
exigiria reescrever o historico e dar force-push --- e aqui o historico e o registro datado que
sustenta o pre-registro dos adendos. O caminho sem perda e um espelho publico separado, sem a
figura, deixando este privado e sincronizado com o Overleaf.
