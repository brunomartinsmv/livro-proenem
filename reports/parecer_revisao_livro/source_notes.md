# Notas de fonte e método

## Escopo da revisão

- Repositório revisado em 23 de agosto de 2026, no commit `71579fb` da branch `main`.
- Leitura dos arquivos versionados, com foco no miolo oficial em `src/partes/`, nos elementos pré-textuais, no arquivo principal, na documentação, no changelog e nos capítulos históricos.
- Compilação integral com `latexmk -pdf src/main.tex`.
- Inspeção do PDF de 167 páginas por folhas de contato e por páginas ampliadas selecionadas.
- Conferência quantitativa por contagem dos capítulos, atividades, respostas e diagramas no código-fonte.
- Comparação editorial com a Matriz de Referência do Enem publicada pelo Inep e conferência pontual dos itens oficiais adaptados.

Esta revisão não mede aprendizagem em sala. Também não substitui leitura jurídica sobre licenças, reprodução de tirinhas ou adaptação de itens oficiais.

## Inventário reproduzível

| Indicador | Resultado | Como foi conferido |
|---|---:|---|
| Páginas do PDF | 167 | `pdfinfo build/main.pdf` |
| Partes didáticas | 8 | sumário e arquivos de `src/partes/` |
| Capítulos | 37 | ocorrências de `\chapter{...}` no miolo oficial |
| Atividades antes do gabarito | 215 | itens de atividades nas sete partes de conteúdo |
| Respostas no gabarito do miolo | 195 | itens enumerados em `gabarito_miolo_atividades.tex` |
| Cobertura do gabarito | 90,7% | 195 dividido por 215 |
| Diagramas TikZ nas sete partes de conteúdo | 30 | ambientes `tikzpicture` no miolo oficial |

As 20 respostas ausentes correspondem aos dois blocos de revisão de Mecânica: oito itens na revisão de Cinemática e doze itens na revisão da parte.

## Distribuição por parte

| Parte | Páginas | Atividades | Diagramas TikZ |
|---|---:|---:|---:|
| Ferramentas básicas | 20 | 27 | 0 |
| Mecânica | 35 | 72 | 5 |
| Energia | 16 | 23 | 8 |
| Gravitação | 9 | 10 | 0 |
| Eletricidade e magnetismo | 13 | 21 | 0 |
| Ondas, óptica e radiação | 24 | 33 | 9 |
| Termologia | 16 | 29 | 8 |
| Fechamento e gabarito | 23 | não comparável | 0 |

As 156 páginas dessas partes, somadas às 11 páginas pré-textuais, totalizam as 167 páginas do PDF.

## Evidências editoriais prioritárias

1. O item da cafeteira aparece em Energia, no fechamento e no gabarito. A conta do livro usa energia fornecida dividida por energia necessária, produzindo 75%. O cálculo físico de eficiência seria energia útil dividida por energia fornecida, o que produziria valor acima de 100% com os dados apresentados. O item oficial foi anulado pelo Inep.
2. O item do iglu é identificado no livro como Enem 2021, mas consta no Enem 2024. O gabarito oficial indica a alternativa A. O livro marca C e omite a tirinha que dá sentido à pergunta.
3. O resumo do capítulo de gases diz que se pode "comprimir um gás com volume constante". Compressão implica redução de volume. A frase contradiz o próprio gráfico e a atividade imediatamente anteriores.
4. O changelog e a apresentação prometem gabarito comentado completo, mas 20 atividades de Mecânica não têm resposta.

## Evidências visuais e de produção

- A compilação terminou sem erro fatal e gerou PDF A4 legível.
- O sumário exibe retângulos vermelhos ao redor de todos os links. O resultado parece uma camada de depuração e domina visualmente cinco páginas.
- O PDF não tem título, autor, assunto ou palavras-chave nos metadados e não é marcado para acessibilidade.
- O log registra caixas de texto que ultrapassam a largura em Fundamentos, Energia, Fechamento e no sumário.
- A seção de trabalho com força oblíqua resolve um exemplo a 60 graus, mas a figura logo abaixo mostra força paralela ao deslocamento e traz a legenda "Força e deslocamento no mesmo sentido".
- O gráfico de meia-vida une os pontos com segmentos retos. Essa escolha pode sugerir decaimento linear por trechos, embora o fenômeno seja exponencial.
- Fundamentos, Gravitação e Eletricidade não têm diagramas TikZ. Em Fundamentos, isso deixa gráficos e vetores sem representação gráfica. Em Eletricidade, circuitos são tratados sem esquemas ou símbolos.

## Matriz de referência e itens oficiais

- Matriz de Referência do Enem, Inep: https://download.inep.gov.br/enem/outros_documentos/enem_matriz_de_referencia_v1.pdf
- Página institucional da matriz, publicada em 17 de julho de 2026: https://www.gov.br/inep/pt-br/assuntos/noticias/enem/inep-publica-matriz-de-referencia-do-enem
- Prova Enem 2024, segundo dia, caderno 11 laranja: https://download.inep.gov.br/enem/provas_e_gabaritos/2024_Dia_2_P1_CN_MT_Caderno_11_Laranja_NVDA.pdf
- Gabarito Enem 2024, segundo dia, caderno 11: https://download.inep.gov.br/enem/provas_e_gabaritos/2024_GB_impresso_D2_CD11.pdf
- Prova Enem 2024, segundo dia, caderno 8 verde ampliado: https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD8_ampliada.pdf
- Prova Enem 2024, segundo dia, caderno 6 cinza, com o item da região deformável: https://download.inep.gov.br/enem/provas_e_gabaritos/2024_PV_impresso_D2_CD6.pdf
- Prova Enem 2016, primeiro dia, caderno 3, com o item de Itaipu: https://download.inep.gov.br/educacao_basica/enem/provas/2016/2016_PV_impresso_D1_CD3_ledor.pdf

A matriz mostra que o livro cobre a espinha dorsal da Física do Enem, mas não documenta a rastreabilidade. Entre os pontos ausentes ou muito breves estão referenciais inerciais e não inerciais, forças internas e externas, evolução do Universo, lei de Coulomb, superfícies equipotenciais, potência de pontos, efeito Joule nomeado, resistividade, símbolos de circuitos, frentes de onda, capacidade térmica e rendimento de Carnot quantitativo.

## Limites e critérios de julgamento

As notas do parecer são julgamento editorial, não resultados de uma escala validada. Elas combinam correção conceitual, adequação ao primeiro contato com Física, progressão, legibilidade, variedade de atividades, rastreabilidade e prontidão para uso autônomo pelo estudante.
