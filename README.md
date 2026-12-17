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
aquisicao, a camada de tarefas, os dois descritores congelados (ResNet18 e DINOv2), as duas fases
exploratorias e a sonda de canal nulo. Cada uma dessas pecas foi registrada antes de rodar e continua
no protocolo com o seu desfecho; o texto diz por que esta fora. Com o piso fora, `main-restricted.tex`
deixou de ter razao de existir e foi removido, e o interruptor `\iffloor` saiu do preambulo junto com
as legendas que o citavam. O estado anterior esta na tag **`full-study-2026-12-16`**, nos dois
repositorios, e `git checkout full-study-2026-12-16 -- .` traz tudo de volta.

```powershell
latexmk -pdf main-transfer.tex
```

Desde 17/12/2026 o documento usa a **classe oficial da MDPI** (`Definitions/`, template ACS
baixado de mdpi.com), com `applsci` e `submit`: numeracao de linhas, bloco de autores e back matter
nos comandos da revista. O build fecha em **27 paginas**, sem erro, sem referencia indefinida e sem
caixa de margem estourada. No Overleaf, a pasta `Definitions/` precisa estar no projeto.

### Os GAPs

O rascunho pode carregar marcadores **`\gap{...}`**, que aparecem no PDF em caixa vermelha e nomeiam
trabalho declarado e ainda nao feito. **Desde 17/12/2026 nao resta nenhum**; `grep -c 'gap{' sec-*.tex`
confere. O ultimo era a secao de explicabilidade, escrita em 17/12 (`sec:discussion-xai`) a partir
dos controles de perturbacao que ja tinham rodado, sem rodada nova.

Fecharam-se em 16/12: os controles de mecanismo na sub-coorte limpa e em particoes de confirmacao
(adendo O --- **H26 falhou**, e com ela a explicacao do efeito); a releitura de equivalencia pelo
bootstrap para as duas estimandas (adendos N e P1, `tables/equivalence.tex`); a coluna de tamanho
amostral, agora emitida pelo gerador; o teste da propriedade de tarefa dentro das bases (adendo P2
--- a permutacao restrita ja registrada e exatamente esse teste, e ela falhou com p = 0,391); e o
estreitamento do gerador, que agora emite so as nove tabelas que o texto le.

Em 30/11/2026 saiu daqui tudo o que nao entra no build: `main.tex` e `main-authors.tex` (os dois
builds do ICML, cego e identificado), `main-mdpi.tex` (o enquadramento anterior, que abria pelo piso
de aquisicao) e os cinco arquivos da folha do ICML. **Nada disso esta perdido**: o historico do git
guarda tudo.

## O eixo do artigo

| peca | conteudo |
|---|---|
| contexto | o artigo do VISAPP 2027 esta aceito, revisado, registrado e vai ser apresentado |
| lacuna | outras bases **no mesmo formato de arquivo** carregam o resultado? |
| pergunta | o minimapa melhora sobre a imagem estatica **sob o mesmo descritor** (LPQ + SVM), e o quanto chega das 83 features cinematicas e de pressao? |
| metodo | duas estimandas por base, seis bases, o participante como unidade; quatro desfechos declarados contra uma margem δ = 0,03 medida e nao herdada; Holm na familia de seis; potencia ao lado de cada nulo |
| resultado | margem acima da banda em duas bases (ParkinsonHW limpa e Zhu, +0,072 e +0,070 em vinte sementes); superior em Zhu, equivalente em Character Trajectories, inconclusivo em quatro; nunca melhor que as features handcrafted; sem mecanismo demonstrado |

Dos **sete** registros com direcao e limiar que tocam este artigo, **tres valeram** (H10, H12, H22) e
**quatro falharam** (H1 e H2, o contraste de tarefa; H8, que fixa a linha de base; H26, o mecanismo).
O artigo e escrito em torno das falhas.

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
**Mas o que o editor leu ja nao descreve o artigo inteiro.** O provisorio anuncia a tarefa como
unidade (trinta fatias em seis bases), o teste da propriedade de tarefa dentro da base e o piso de
aquisicao, sob o titulo anterior (*Transfer, Equivalence, or Neither?*). O titulo mudou em 01/12, e
o recorte de 16/12 tirou o piso e a camada de tarefas. A carta de apresentacao precisa dizer isso ao
editor; quem a envia e o Angel, porque o convite --- e a isencao da APC --- estao no nome dele.

O pacote (titulo, resumo, palavras-chave e a carta para o editor convidado escrever a editora de
secao) sai do `scripts/x10_editor_package.py` no repositorio de pesquisa, que se recusa a rodar se
qualquer um dos tres divergir do `main-transfer.tex`. **Hoje ele se recusa**, de proposito: o resumo
do manuscrito foi reescrito em 01/12 e de novo em 16/12, e o pacote ainda carrega o provisorio de 225
palavras que foi enviado. Atualizar o pacote e decisao de quem for reenviar.

## As tabelas e a figura do artigo sao geradas -- nao editar a mao

As nove tabelas de `tables/` e `figures/examples.png` saem do repositorio de pesquisa, pelos
scripts `x3_paper_tables.py` e `x6_paper_figure.py`. Nada aqui calcula metrica, e e assim de
proposito: nenhum numero do texto pode divergir da rodada que o produziu. Oito tabelas vem de
`runs/`; o funil de triagem vem de `protocols/screening.csv`, que e uma linha por base candidata com
o motivo ao lado, porque ali nao ha rodada a fazer --- a entrada e a leitura dos depositos alheios.

Cada tabela abre com um aviso de quatro linhas dizendo isso. Vale repetir aqui porque no Overleaf o
aviso e facil de ignorar: **um numero ajeitado a mao numa tabela e perdido na proxima
regeneracao**, e ate la deixa de corresponder a rodada. Para mudar um numero, muda-se a rodada ou o
gerador.

A prosa das secoes e a bibliografia, essas sim, editam-se livremente aqui e no Overleaf.

### As duas folhas de apoio, que nao entram no PDF

`figures/method-flow.pdf` (o metodo numa pagina A4) e `figures/stats-flow.pdf` (a analise
estatistica numa pagina) sao material de apoio para os coautores, desenhado por `method-flow.py` e
`stats-flow.py` na mesma pasta. **Nenhuma das duas e incluida no `main-transfer.tex`**, e os numeros
delas foram copiados a mao das tabelas geradas: se divergirem, vale a tabela. Rodar o script da
propria folha a redesenha; do repositorio de pesquisa, que tem o matplotlib no `.venv`:

```powershell
.venv\Scripts\python ..\handwriting-acquisition-floor-paper\figures\stats-flow.py
```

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

## O que falta antes da submissao (30/12/2026)

Resolvido em 17/12/2026: autoria e ordem (Munif, Jamily, Igor, Andre, Yandre, Angel; os alunos a
frente, o orientador principal por ultimo); financiamento com a redacao do VISAPP 2027; etica para
analise secundaria; rota de acesso de cada base na *Data Availability Statement*; o PaHaW declarado
como a unica base admitida fora da clausula de acesso, e a diferenca entre o +0,031 publicado e o
+0,002 daqui explicada nos Resultados; resumo em 195 palavras; e o codigo e os protocolos publicados
em **https://github.com/munifgebara/pen-dynamics-transfer**, uma copia filtrada do `PDM2` (sem
`docs/`, sem correspondencia, sem material de editora, e-mail dos commits trocado para o de
correspondencia). Essa copia e um retrato: commits novos no `PDM2` nao chegam la sozinhos.

Falta:

1. **Os papeis CRediT**, rascunhados, para os coautores confirmarem.
2. **A carta de apresentacao**, que precisa dizer ao editor o que mudou desde o resumo provisorio e
   citar o convite ao Angel.


## Antes de tornar publico

`figures/examples.png` **esta versionado aqui**: sem ele o documento nao compila no Overleaf. Mas a
figura traz tracos de gravacoes das bases, que nao sao nossas para redistribuir, e por isso este
repositorio fica privado.

E nao basta apaga-la num commit novo: ela entrou em `a25682b` e esta no historico desde entao, de
modo que num repositorio publico o blob continuaria acessivel pelo SHA. Abrir *este* repositorio
exigiria reescrever o historico e dar force-push --- e aqui o historico e o registro datado que
sustenta o pre-registro dos adendos. O caminho sem perda e um espelho publico separado, sem a
figura, deixando este privado e sincronizado com o Overleaf. E por isso que a *Data Availability
Statement* aponta para `pen-dynamics-transfer`, e nao para ca.
