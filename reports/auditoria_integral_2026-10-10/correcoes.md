# Correções da auditoria integral

As correções foram aplicadas ao estado local em 10 e 11 de outubro de 2026. Os achados originais em [README.md](README.md), [achados.json](achados.json) e [evidencias.json](evidencias.json) preservam o diagnóstico e os hashes da auditoria. Este registro descreve as fontes corrigidas.

Os 29 achados de conteúdo, navegação, fontes e diagramação foram corrigidos. Para A25, a implementação técnica está concluída em uma segunda versão do PDF; a validação com leitor de tela permanece pendente. Não se declara conformidade PDF/UA. A cadeia ABNT usa `memoir`, incompatível com a marcação atual; a versão marcada usa `book`, com os mesmos inputs e paginação diferente.

O miolo tem 228 atividades e 228 respostas em 46 blocos. O fechamento tem 22 ocorrências de questões e 22 respostas. Quatro itens oficiais se repetem, portanto 250 ocorrências não são 250 problemas distintos. Há 38 capítulos e 41 diagramas com descrições alternativas. Os diagramas e as mudanças locais anteriores ao pedido foram preservados.

O [painel de correções](correcoes.html) permite filtrar por prioridade e estado.

## Registro por achado

### A01

A resposta identifica o pé exercendo força para trás no chão e o chão exercendo atrito estático para frente no pé. As forças atuam em corpos distintos.

Fonte atual: [src/partes/gabarito_miolo_atividades.tex](../../src/partes/gabarito_miolo_atividades.tex#L304).

### A02

O critério usa a mantissa comparada com √10. A resposta de 0,004 m passou a 10⁻² m.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L410).

### A03

O item Itaipu/chuveiro pede a razão em notação científica e foi movido para depois da apresentação desse conteúdo, com sua resposta correspondente.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L348).

### A04

O enunciado compara massas iguais, com calor recebido igual e sem mudança de estado. A resposta aplica Q=mcΔT sob essas condições.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L185).

### A05

O texto separa polarização de eletrização e ensina indução com aterramento, incluindo a ordem de retirada do fio e do bastão.

Fonte atual: [src/partes/eletricidade_magnetismo.tex](../../src/partes/eletricidade_magnetismo.tex#L42).

### A06

Carnot usa 1−Tf/Tq em kelvin, com exemplos de 50% e 40%, e uma atividade com resposta comentada.

Fonte atual: [src/partes/termologia.tex](../../src/partes/termologia.tex#L449).

### A07

A rejeição de calor aparece como limite da segunda lei, inclusive no caso ideal. Perdas reais são discutidas separadamente.

Fonte atual: [src/partes/termologia.tex](../../src/partes/termologia.tex#L421).

### A08

A proporção inversa exige produto constante. O texto inclui comparação por duplicação e um contraexemplo de duas grandezas que variam em sentidos opostos.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L812).

### A09

A aceleração média é definida por Δv/Δt, com símbolos, unidade e exemplo, antes dos exercícios. As equações de MRUV exigem aceleração constante.

Fonte atual: [src/partes/mecanica.tex](../../src/partes/mecanica.tex#L204).

### A10

O texto prepara Pitágoras com um triângulo; energia define cosseno como projeção; mecânica apresenta densidade; eletricidade define ohm e hidrostática define pascal.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L731).

### A11

Os exemplos que identificam distância e deslocamento declaram trajetória reta, sentido e ausência de retorno. O exemplo local de MRU delimita um trecho reto.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L486).

### A12

A área v×t considera o sinal. Um gráfico com ida e volta distingue deslocamento e distância; as atividades e respostas usam seus dados.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L779).

### A13

A expressão FΔt explicita força constante ou média; a mudança da quantidade de movimento usa o impulso da força resultante.

Fonte atual: [src/partes/mecanica.tex](../../src/partes/mecanica.tex#L754).

### A14

A coluna gera Δp=ρgh; a pressão total é p0+ρgh. O texto define densidade e pascal e apresenta um exemplo numérico.

Fonte atual: [src/partes/mecanica.tex](../../src/partes/mecanica.tex#L1076).

### A15

A conservação de energia mecânica exige as condições do sistema e trabalho das forças consideradas. Um motor sem atrito serve de contraexemplo à regra anterior.

Fonte atual: [src/partes/energia.tex](../../src/partes/energia.tex#L313).

### A16

O painel solar é explicado por separação de cargas no semicondutor; a emissão externa de elétrons de um metal é distinguida desse processo.

Fonte atual: [src/partes/ondas_optica_radiacao.tex](../../src/partes/ondas_optica_radiacao.tex#L748).

### A17

O resumo conserva a ressalva: a refração altera a velocidade e pode alterar a direção. Na incidência normal, a direção não muda.

Fonte atual: [src/partes/ondas_optica_radiacao.tex](../../src/partes/ondas_optica_radiacao.tex#L748).

### A18

L é energia por unidade de massa, em J/kg. Os símbolos precedem Q=mL e a temperatura constante exige substância pura sob pressão constante.

Fonte atual: [src/partes/termologia.tex](../../src/partes/termologia.tex#L229).

### A19

As três perguntas da revisão e as três da lista de fórmulas receberam respostas orientadoras. O fechamento agora tem 22 questões e 22 comentários.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L205).

### A20

O índice usa os 33 números globais dos capítulos. Todos os 46 blocos têm links entre as atividades e suas respostas, nos dois sentidos.

Fonte atual: [src/partes/gabarito_miolo_atividades.tex](../../src/partes/gabarito_miolo_atividades.tex#L1).

### A21

Foram acrescentados dez diagramas: triângulo, gráfico com sinal, forças, elipse com foco, circuito fechado, série, paralelo, espelho, lente e curva de aquecimento. O conjunto tem 41 figuras.

Fonte atual: [src/partes/eletricidade_magnetismo.tex](../../src/partes/eletricidade_magnetismo.tex#L313).

### A22

Treze atividades novas exercitam gráficos com sinal, circuitos, consumo, meia-vida, aquecimento e Carnot. Todas têm respostas; o miolo passou de 215 a 228 atividades.

Fonte atual: [src/partes/eletricidade_magnetismo.tex](../../src/partes/eletricidade_magnetismo.tex#L354).

### A23

A tabela foi desagregada em tópicos por área, com limites de cálculo e atividade. Lacunas deliberadas aparecem como parciais ou ausentes. Não se atribui uma edição 2026 não comprovada à matriz.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L260).

### A24

A revisão de Itaipu pede o cálculo da potência antes de subtrair; a questão de sirene exige inferir ambos os deslocamentos de frequência. Os apoios guiados do miolo e as repetições são identificados na rastreabilidade.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L154).

### A25

Foi criada a versão LuaLaTeX com classe book, marcação de títulos, listas e tabelas, descrições das 41 figuras e MathML associado. O PDF de impressão mantém a classe ABNT. Teste com leitor de tela e certificação PDF/UA permanecem pendentes.

Fonte atual: [src/leitura_marcada.tex](../../src/leitura_marcada.tex#L1).

Fonte atual: [src/acessibilidade.tex](../../src/acessibilidade.tex#L1).

### A26

A questão PUC-Rio foi identificada como vestibular 2002, questão 13. A atribuição Unesp sem fonte foi substituída por questão própria. O prefácio usa um trecho verificável do original francês, com tradução própria e capítulo.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L372).

### A27

A licença CC BY-NC-ND foi delimitada ao conteúdo autoral, preservando a escolha existente. Os materiais de terceiros e suas fontes aparecem como exceções. Não houve determinação jurídica de permissões individuais.

Fonte atual: [src/pre-textuais/direitos-autorais.tex](../../src/pre-textuais/direitos-autorais.tex#L13).

### A28

A cobertura usa seis blocos por área, em tamanho normal, distribuídos em mais páginas. A rastreabilidade aparece em lista legível. As páginas foram renderizadas e ampliadas; não houve prova impressa.

Fonte atual: [src/partes/fechamento.tex](../../src/partes/fechamento.tex#L311).

### A29

Os rótulos do carrinho acompanham as alturas próximas de 1 e 3 e o topo em 2. A legenda identifica a referência horizontal e ressalva o efeito do atrito.

Fonte atual: [src/partes/energia.tex](../../src/partes/energia.tex#L370).

### A30

A notação decimal e eletromagnético foram padronizados; unidades usam tipo reto, preservando variáveis. A promessa de tratamento completo de movimento em duas dimensões foi delimitada ao conteúdo desta edição.

Fonte atual: [src/partes/fundamentos.tex](../../src/partes/fundamentos.tex#L157).

## Verificação

As duas compilações integrais, as contagens por bloco, os destinos de navegação, os hashes e a inspeção estrutural dos PDFs estão registrados em [verificacao_correcao.json](verificacao_correcao.json). Foram examinadas as 188 páginas de impressão em folhas de contato e ampliadas as páginas dos recursos novos, das tabelas e dos gabaritos. A versão marcada recebeu inspeção de estrutura e de páginas afetadas.

```bash
latexmk -pdf src/main.tex
latexmk -lualatex src/leitura_marcada.tex
git diff --check
```

Os PDFs locais estão em `build/main.pdf` e `build/leitura_marcada.pdf`. São artefatos ignorados pelo Git. Esta validação precedeu a preparação do PR solicitado em seguida; a edição não foi publicada. A cópia do estado anterior às correções está em `build/correcao_auditoria_2026_10_10/baseline/`, com manifesto de hashes.

## Fontes verificadas para as alterações

- [PUC-Rio, vestibular 2002, Física, questão 13](https://www.puc-rio.br/vestibular/repositorio/provas/2002/fisi_o23.html).
- [Dumas, Le Comte de Monte-Cristo, tomo I, capítulo XVII](https://www.gutenberg.org/files/17989/17989-h/17989-h.htm). Tradução própria do trecho curto do prefácio.
- [LaTeX, compatibilidade de classes com PDF marcado](https://latex3.github.io/tagging-project/tagging-status/full) e [instruções de marcação](https://tagging-project.latex-project.org/documentation/usage-instructions).
- [OpenStax, mudanças de fase e calor latente](https://openstax.org/books/physics/pages/11-3-phase-change-and-latent-heat).
- [Creative Commons, identificação de materiais de terceiros](https://wiki.creativecommons.org/wiki/Marking/Creators/Marking_third_party_content).

Os quatro gabaritos oficiais permanecem B, D, C e A na ordem usada na apostila. Sua conferência com documentos do Inep está registrada na auditoria original. Não foi feita uma avaliação jurídica dos direitos de cada material.

## Testes antes do PR

As compilações foram repetidas após o pedido de teste. A inspeção adicional encontrou as duas tabelas flutuantes agrupadas no fim da árvore de leitura. A configuração da versão marcada passou a mantê-las na posição lógica do texto. Os marcadores vazios de fórmulas foram separados dos segmentos com conteúdo visível ao avaliar a sequência entre páginas.

O [teste estrutural](testar_estrutura_pdf.py) confere os vínculos entre os segmentos marcados e a árvore, a sequência de páginas dos segmentos visíveis, títulos amostrados, descrições de figuras e MathML associado não vazio. O resultado está em [teste_acessibilidade.json](teste_acessibilidade.json). Ele não substitui um leitor de tela.

```bash
python3 -m venv build/accessibility-venv
build/accessibility-venv/bin/python -m pip install pypdf==6.20.0
build/accessibility-venv/bin/python reports/auditoria_integral_2026-10-10/testar_estrutura_pdf.py build/leitura_marcada.pdf
```

O teste com leitor de tela não pôde ser iniciado. As tentativas de abrir uma janela controlável do Preview e do Finder retornaram `Computer Use server error -10005: cgWindowNotFound`. Nenhuma configuração do leitor de tela foi alterada. A certificação PDF/UA permanece fora do resultado declarado.

A comparação com os PRs existentes também permitiu ajustar a frase de aceleração negativa para tratar do módulo da velocidade, padronizar o raio centrípeto como R e a pressão dos gases como p, retirar resistividade de uma resposta que não prepara esse termo, nomear a lei de Stevin e atualizar a referência à edição nos agradecimentos. Os PRs #3, #4 e #5 contêm alterações sobrepostas; não foram fechados ou integrados nesta tarefa.

## Correções após as revisões do Grok e do Gemini

Grok 4.7 pelo Cursor e Gemini 3.8 Flash (High) pelo Antigravity revisaram o PR #6 no commit `26bdc83579f4634cb0be2edf02d2b73f1e857a4c`. As análises se concentraram nas correções, nas fórmulas e na cadeia de acessibilidade; não comprovam a leitura de cada parágrafo da apostila. Os ajustes abaixo foram integrados sobre `9447406b5ee9f87b6ffc37605d19df6e15e376b0`, preservando o commit concorrente de variáveis, torque e links.

- A configuração de apresentação da contracapa permanecia ativa e atribuía esse papel às 46 tabelas. A macro de cabeçalho agora restaura `table/tagging=true` antes de declarar a primeira linha. O PDF distingue 31 tabelas de dados e 15 de apresentação. A tabela de consumo já recebeu o cabeçalho no commit concorrente.
- Duas ocorrências de grama em Fundamentos passaram de `g` em itálico para `\mathrm{g}`. Variáveis físicas permanecem em itálico.
- A versão do pacote que fornece a variável privada dos floats está registrada na fonte e no README. A migração para uma chave pública depende de uma opção equivalente do latex-lab.
- O teste estrutural exige cabeçalhos nas tabelas de dados e rejeita cabeçalhos em tabelas com papel de apresentação. Ele verifica os 38 títulos de capítulos das oito partes na árvore do miolo, sem aceitar as ocorrências no sumário. Também compara as coordenadas verticais das linhas de cada tabela, com tolerância de três pontos. Não tenta ordenar fórmulas, índices ou desenhos por altura.
- Os acumuladores do validador passaram para uma função de extração por página. Foi mantido o script procedural, sem criar uma classe somente para guardar estado. Essa decisão trata a preocupação com escopo compartilhado sem a reestruturação opcional sugerida pelo Gemini.

O teste ampliado rejeita o PDF anterior, que tinha tabelas de dados com papel de apresentação. Também rejeita três cópias de teste com falhas inseridas: linhas de tabela invertidas, cabeçalhos removidos e um título de capítulo sem seu papel estrutural. No PDF atual, passaram 12.246 vínculos MCID, 90 células de cabeçalho, 172 transições de linhas de tabela e 1.101 arquivos MathML. As duas compilações terminaram sem erro fatal, referência indefinida ou overfull. Foram renderizadas e inspecionadas três páginas de cada edição, sem cortes ou sobreposições observados. As evidências atuais estão em `teste_acessibilidade.json` e `verificacao_correcao.json`. O manifesto histórico da auditoria original permanece intacto.

O teste manual com leitor de tela continua pendente. Antes da publicação final, registrar o leitor e sua versão, testar navegação por títulos e links de gabarito, leitura de tabelas de dados, descrições de figuras e inteligibilidade de fórmulas. O teste automatizado não verifica toda a ordem interna de cada página e não certifica PDF/UA.
