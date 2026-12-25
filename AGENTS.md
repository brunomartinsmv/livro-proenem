# AGENTS.md

Instrucoes para agentes trabalhando neste repositorio.

## Contexto do projeto

Este repositorio contem a fonte LaTeX da apostila **Fisica Basica**, preparada para o PRO-ENEM. O PRO-ENEM e um cursinho popular vinculado a universidade, que tem como objetivo auxiliar estudantes de escolas publicas da Baixada Cuiabana na preparacao para o Exame Nacional do Ensino Medio (ENEM), contribuindo para a ampliacao do acesso ao ensino superior. O texto deve ser direto, didatico e progressivo, sem pressupor familiaridade previa com formalismo fisico.

O objetivo operacional do projeto e manter um PDF grande e navegavel para revisao, enquanto os capitulos completos substituem gradualmente trechos provisorios.

## Publico-alvo

- Estudantes de **escolas publicas**, em contexto de **baixa renda**, da Baixada Cuiabana.
- O PRO-ENEM e, para todos os estudantes, o **primeiro contato com Fisica**. Nao pressupor que ja viram Fisica na escola de forma consistente.
- Escolaridade variada e, em geral, **sem familiaridade com simbolos, vocabulario tecnico ou formalismo** de nivel universitario.
- O livro prepara para o ENEM, mas o caminho deve ser **gradual**: primeiro compreender, depois calcular, depois interpretar em contexto.

## Voz e estilo do texto

- Escrever como um **professor de licenciatura** escreveria para uma turma de ensino medio: didatico, paciente, com passos explicitos e retomadas quando necessario.
- O autor do repositorio pode ser **bacharel** em Fisica, mas o texto **nao deve soar como artigo academico**, manual de graduacao ou lista seca de formulas.
- Antes de cada formula nova, apresentar o **fenomeno**, um **exemplo concreto** e o **significado de cada simbolo**.
- Introduzir termos tecnicos aos poucos. Na primeira vez, **definir em portugues claro**; evitar estrangeirismos sem traducao (por exemplo, preferir ``regiao deformavel'' a ``crumple zone'').
- Preferir frases curtas e perguntas-guia do tipo ``o que mede isso?'' e ``por que isso acontece?''.
- Em questoes do ENEM, manter o estilo da prova, mas **nao assumir que o estudante ja domina o vocabulario** usado no enunciado. Quando necessario, acrescentar uma frase de apoio antes da questao.

## Estrutura

- `src/main.tex` configura a edição de impressão com a classe local e as margens ABNT.
- `src/leitura_marcada.tex` configura a edição com marcação estrutural em LuaLaTeX.
- `src/conteudo.tex` define a ordem compartilhada dos pré-textuais, do sumário e das partes.
- `src/partes/` reúne o miolo oficial por áreas da Física.
- `src/pre-textuais/` reúne a capa, o prefácio e as demais páginas introdutórias.
- `src/capitulos/`: acervo historico, somente para leitura. Os arquivos duplicam assuntos do miolo com notacao e estrutura anteriores a versao oficial; nao editar nem usar como base.
- `src/classes/`: classe LaTeX local usada pelo projeto.
- `latexmkrc`: configuracao de compilacao; envia saidas para `build/`, gera `build/versao.tex` a partir da tag Git e ajusta `TEXINPUTS` com separador compativel com macOS/Linux e Windows.

## Regras de edicao

- Edite o miolo oficial em `src/partes/`, nao em `src/capitulos/`, salvo quando o pedido tratar explicitamente de capitulos avulsos.
- Mantenha a configuração em cada ponto de entrada e a ordem do conteúdo em `src/conteudo.tex`.
- Cada arquivo que define uma parte deve começar com `\part{...}`. O fechamento inclui o gabarito do miolo de um arquivo próprio.
- Cada capitulo deve usar `\chapter{...}` e organizar o conteudo com secoes, subsecoes, exemplos e atividades.
- O sumario deve mostrar partes, capitulos e secoes. Subsecoes ficam fora do sumario.
- Nao altere `src/classes/abntex2UFMT.cls` sem uma razao clara e sem compilar o documento inteiro.
- Preserve arquivos gerados fora do versionamento. PDFs, auxiliares do LaTeX e temporarios devem ficar em `build/` ou ser limpos.

## Padrao didatico

- Use portugues brasileiro claro e acessivel.
- Escreva com respeito e sem tom paternalista: considere o publico e suas necessidades didaticas, mas nao trate o estudante como incapaz ou como objeto de pena.
- Lembre que o leitor esta tendo o **primeiro contato com Fisica**: nao pule etapas e nao acumule muitos conceitos novos na mesma secao.
- Prefira frases curtas, com encadeamento explicito entre ideia fisica, exemplo e formula.
- Ao introduzir formulas, explique antes o fenomeno e as grandezas envolvidas.
- Ao usar simbolos ($v$, $\Delta s$, $Q$, $f_0$ etc.), diga em portugues o que cada um representa na primeira vez da secao.
- Sempre que possivel, conecte o conteudo a situacoes de ENEM, cotidiano, leitura de tabelas, graficos ou interpretacao de fenomenos.
- Evite jargoes sem explicacao. Quando um termo tecnico for necessario, defina-o no primeiro uso.
- Atividades devem ser graduais: comecar por reconhecimento conceitual, depois calculos simples, depois interpretacao.
- Evite repetir blocos `O que aprendemos?` dentro das secoes. Concentre a revisao em `\section*{Resumo do capítulo}` ou `\section*{Resumo da parte}`.
- Quando uma secao precisar de orientacao inicial, prefira um bloco curto `\subsection*{Ideia central}` com 2 ou 3 frases. Nao use `TL;DR` no texto da apostila.

## Padrao LaTeX

- Use `\section`, `\subsection`, `\subsection*`, `itemize`, `enumerate`, `equation` e `align` de forma simples.
- Para tabelas didaticas, use bordas completas quando o pedido exigir legibilidade escolar:
  - colunas no formato `|l|l|l|` ou equivalente;
  - `\hline` no topo, no cabecalho, entre linhas e no fim.
- Evite misturar `booktabs` (`\toprule`, `\midrule`, `\bottomrule`) com tabelas de bordas completas.
- Nao adicione pacotes novos sem necessidade. Se precisar de um pacote, configure o preâmbulo da edição que o usa. Compile as duas edições se o conteúdo compartilhado depender dele.

## Compilação e verificação

Siga os [requisitos do README](README.md#como-compilar) e compile as duas edições da raiz antes de concluir mudanças em arquivos `.tex`:

```bash
latexmk -pdf src/main.tex
latexmk -lualatex src/leitura_marcada.tex
```

Durante a edição, confira só a parte alterada com `scripts/rascunho.sh PARTE` (ex.: `mecanica`; acrescente `--marcada` para a edição em LuaLaTeX). Referências a outras partes saem como `??`. O rascunho não substitui a compilação completa acima.

Confira `build/main.pdf` e `build/leitura_marcada.pdf`, revise o escopo do diff e mantenha as saídas geradas fora do Git.

## Changelog

Mudancas notaveis devem ser registradas em `CHANGELOG.md`, seguindo Keep a Changelog 1.1.0:

- manter `## [Unreleased]` no topo;
- agrupar por `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` e `Security`, quando aplicavel;
- usar datas em formato ISO `YYYY-MM-DD` para versoes publicadas;
- registrar mudancas para humanos, nao despejos de `git log`.
