<p align="center">
  <a href="https://www.instagram.com/proenemufmt_/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/logo-proenem.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/logo-proenem-claro.svg">
      <img alt="Logo PRÓ-ENEM UFMT" src="assets/logo-proenem-claro.svg" width="180">
    </picture>
  </a>
</p>

# Física Básica — Apostila do PRÓ-ENEM

Apostila de **Física Básica**, material didático desenvolvido no âmbito do [**Projeto de Extensão PRÓ-ENEM**](https://www.instagram.com/proenemufmt_/) (Curso de Física – Licenciatura, Universidade Federal de Mato Grosso — UFMT).

O **PRÓ-ENEM** é um cursinho popular vinculado à universidade que apoia estudantes de escolas públicas da Baixada Cuiabana na preparação para o Exame Nacional do Ensino Médio (ENEM), contribuindo para ampliar o acesso ao ensino superior.

**Autores:** Bruno Martins Mendes Vieira, Gustavo Costa Queiroz e Hilton Elpídio Pereira Cardoso.

---

## Baixar a apostila (PDF)

As edições compiladas da apostila ficam disponíveis na página de [Releases do repositório](https://github.com/brunomartinsmv/livro-proenem/releases), sem necessidade de instalar LaTeX nem criar conta no GitHub:

- **`main.pdf`**: edição de leitura e impressão (formato A4, margens ABNT).
- **`leitura_marcada.pdf`**: edição com marcação estrutural, descrições textuais das figuras e fórmulas com MathML associado.

Para baixar, abra a versão mais recente em [https://github.com/brunomartinsmv/livro-proenem/releases](https://github.com/brunomartinsmv/livro-proenem/releases) e clique no arquivo desejado na seção **Assets**.

---

## Proposta didática

Para todos os estudantes atendidos pelo projeto, o PRÓ-ENEM representa o **primeiro contato com a Física**. Por isso, a apostila foi escrita sem pressupor domínio prévio de formalismo ou vocabulário técnico:

- **Progressão gradual:** primeiro o fenômeno e um exemplo concreto; depois o significado de cada símbolo e a expressão matemática; por fim, a interpretação em situações do cotidiano e do ENEM.
- **Linguagem de sala de aula:** texto claro, direto e respeitoso, voltado para estudo, revisão em sala e planejamento de aulas.
- **Conexão regional:** capítulos de Calor, Energia e Eletricidade trazem exemplos da Baixada Cuiabana, com dados climáticos do INMET e informações da UHE Manso divulgadas pela operadora. Exemplos hipotéticos (como tarifa de energia e potência de ar-condicionado) declaram explicitamente suas hipóteses.
- **Cobertura transparente:** a apostila cobre de forma seletiva os objetos de Física da Matriz de Referência do ENEM (Inep). O capítulo *Fontes e rastreabilidade*, no fechamento, documenta objeto a objeto o que está *coberto*, *parcial* ou *ausente* e registra a origem das questões oficiais adaptadas. Todas as linhas marcadas como *coberto* contam com atividades correspondentes; da lista de fórmulas, a gravitação universal tem atividade numérica por proporção (sem substituição da constante $G$), a energia do fóton ($E = hf$) segue apenas qualitativa (por isso ambos os temas permanecem marcados como *parcial*), e Óptica continua *parcial* — embora reflexão já conte com treino numérico — pelos demais limites registrados na tabela.

As diretrizes editoriais e didáticas completas estão em [`AGENTS.md`](AGENTS.md).

---

## O que a apostila reúne

A edição inicial (`v1.0.0`) reúne:

- **8 partes e 38 capítulos**, cobrindo desde ferramentas matemáticas básicas até termodinâmica, eletromagnetismo, óptica, ondas e radiação.
- **Guia de uso ([`src/pre-textuais/como-usar.tex`](src/pre-textuais/como-usar.tex)):** incluído logo após o sumário, orienta tanto estudantes em estudo autônomo quanto professores e monitores na montagem de aulas, com mapa de dependências entre as partes e remissão à tabela de cobertura.
- **369 atividades no miolo** (distribuídas em 62 blocos) com **369 comentários de resposta**, incluindo **56 questões de múltipla escolha** (cinco alternativas) no formato do ENEM.
- **34 ocorrências de questões no fechamento** com respostas comentadas, incluindo um **simulado autoral integrador de 12 itens** (sem fornecimento de fórmulas). Ao todo são 403 ocorrências (369 + 34), mas quatro itens oficiais se repetem entre o miolo e o fechamento; logo, o total não corresponde a 403 problemas distintos.
- **Questões autorais no estilo ENEM por área:** 3 ou 4 itens em cada um dos 6 capítulos de Eletricidade, e 3 itens em cada um dos 6 capítulos de Calor e dos 4 capítulos de Ondas, Óptica e Radiação, com tabelas, cinco alternativas e gabarito comentado.
- **59 diagramas nativos em TikZ**, além de treino de leitura de gráficos, circuitos e consumo de energia ao longo dos capítulos.

---

## Organização do conteúdo

O miolo oficial fica em `src/partes/`, com um arquivo `.tex` por grande área, incluídos em ordem por [`src/conteudo.tex`](src/conteudo.tex):

| Parte | Arquivo | Capítulos | Foco principal |
| :--- | :--- | :---: | :--- |
| **1. Ferramentas Básicas da Física** | `src/partes/fundamentos.tex` | 3 | Grandezas, unidades, prefixos do SI, notação científica, gráficos e vetores |
| **2. Movimento, Forças e Equilíbrio** | `src/partes/mecanica.tex` | 7 | Cinemática, leis de Newton, atrito, impulso, movimento circular, torque e hidrostática |
| **3. Trabalho, Energia e Potência** | `src/partes/energia.tex` | 4 | Trabalho, potência, energia mecânica, conservação e rendimento |
| **4. Gravitação e Universo** | `src/partes/gravitacao.tex` | 3 | Peso e gravidade, gravitação universal, leis de Kepler, marés e modelos de Universo |
| **5. Eletricidade e Magnetismo** | `src/partes/eletricidade_magnetismo.tex` | 6 | Eletrostática, potencial, lei de Ohm, circuitos, potência, consumo e magnetismo |
| **6. Ondas, Óptica e Radiação** | `src/partes/ondas_optica_radiacao.tex` | 4 | Ondulatória, som, espelhos, lentes, instrumentos ópticos, ondas eletromagnéticas, efeito fotoelétrico e radioatividade |
| **7. Calor e Termodinâmica** | `src/partes/termologia.tex` | 6 | Temperatura, calor, dilatação, gases ideais, leis da Termodinâmica e clima |
| **8. Fechamento** | `src/partes/fechamento.tex` | 5 | Revisão por competências, lista de fórmulas comentada, simulado ENEM, gabarito comentado e rastreabilidade |

Cada arquivo de parte começa com `\part{...}` e reúne os capítulos da área. O gabarito comentado das atividades do miolo fica em `src/partes/gabarito_miolo_atividades.tex`, incluído pelo fechamento.

---

## Como compilar

Use uma instalação completa do [TeX Live 2026](https://tug.org/texlive/), com os pacotes atualizados. A edição marcada depende de `latex-lab`, `tagpdf`, `luamml` e `unicode-math`. Se você já usa uma instalação reduzida, confira se ela inclui também os pacotes da edição de impressão, como `abntex2` e `babel-portuges`.

Em um clone novo, execute os comandos abaixo da raiz. O [`latexmkrc`](latexmkrc) direciona as saídas para `build/`, gera `build/versao.tex` a partir da tag Git mais recente (com valor padrão `em desenvolvimento` se compilado sem Git) e configura `TEXINPUTS` para macOS, Linux e Windows. O workflow [Compilar apostila](.github/workflows/compilar-apostila.yml) verifica as duas edições em pull requests, em pushes na `main` e sob demanda, usando uma imagem fixa do TeX Live 2026.

### Versão de impressão (padrão ABNT)

```bash
latexmk -pdf src/main.tex
```

- **Saída:** `build/main.pdf`
- **Formato:** A4, fonte 12 pt, margens ABNT (3 cm superior/esquerda; 2 cm inferior/direita), títulos em escala contida e sumário limitado até seções (`x.x`), mantendo subseções (`x.x.x`) fora do sumário.
- O arquivo `src/main.tex` declara caminhos de busca para a classe local (`src/classes/`), permitindo compilar também de dentro de `src/` com `latexmk -pdf main.tex`.

### Versão com marcação estrutural (LuaLaTeX)

```bash
latexmk -lualatex src/leitura_marcada.tex
```

- **Saída:** `build/leitura_marcada.pdf`
- O cache de fontes Lua fica em `build/tex-cache`.
- **Diferença de classe:** compartilha exatamente o mesmo conteúdo via `src/conteudo.tex`, com paginação distinta. Como a classe ABNT (`abntex2UFMT`) depende de `memoir` — ainda incompatível com a cadeia de marcação usada —, esta edição utiliza `book`.

### Conferir uma parte só

Durante a edição, compile apenas a parte alterada:

```bash
scripts/rascunho.sh mecanica
scripts/rascunho.sh mecanica --marcada
```

O PDF sai em `build/rascunho-mecanica.pdf`, e referências a outras partes aparecem como `??`. Antes de concluir, compile as duas edições completas.

### Limpar os PDFs e os auxiliares do latexmk

```bash
latexmk -C -pdf src/main.tex
latexmk -C -lualatex src/leitura_marcada.tex
```

O cache de fontes e o HTML intermediário do LuaMML podem permanecer em `build/`. O Git ignora todo esse diretório.

---

## Como lançar uma nova versão

A versão exibida na página de direitos autorais (`src/pre-textuais/direitos-autorais.tex`) e na contracapa (`src/pre-textuais/contracapa.tex`) é preenchida automaticamente a partir da tag Git durante a compilação, sem editar arquivos `.tex`.

Para publicar uma nova versão `vX.Y.Z`:

1. Atualize `CHANGELOG.md` (e `CITATION.cff`, se a versão mudar) na `main`.
2. Crie e envie a tag no formato `vX.Y.Z`:

```bash
git tag -a v1.1.0 -m "Versão 1.1.0"
git push origin v1.1.0
```

Ao receber uma tag `vX.Y.Z`, o workflow [Publicar release da apostila](.github/workflows/publicar-release.yml) compila `main.pdf` e `leitura_marcada.pdf` com o número da tag e cria (ou atualiza) o Release correspondente em [Releases](https://github.com/brunomartinsmv/livro-proenem/releases) com os dois PDFs anexados.

---

## Acessibilidade e validação estrutural

A edição marcada (`build/leitura_marcada.pdf`) incorpora marcação de títulos, listas, cabeçalhos semânticos de tabelas, descrições textuais para os 59 diagramas e o logo da capa, além de **MathML associado** às fórmulas.

- **O que já passou na inspeção automática:** a verificação de sequência da árvore estrutural e dos segmentos marcados foi aprovada. O script [`testar_estrutura_pdf.py`](reports/auditoria_integral_2026-10-10/testar_estrutura_pdf.py) confere os 38 títulos de capítulos das oito partes (sem usar o sumário como evidência), separa as **52 tabelas de dados** das **76 tabelas de apresentação**, exige cabeçalhos apenas nas primeiras e verifica a sequência vertical das linhas.
- **Limitações e pendências antes da publicação:** a inspeção automática não cobre toda a ordem de leitura interna de cada página e **não equivale a certificação PDF/UA**. O teste com leitor de tela não pôde ser iniciado por falha de automação de janelas; falta validar manualmente a navegação por títulos, a leitura de tabelas, as descrições das figuras e a leitura das fórmulas em um leitor de tela, registrando programa, versão e resultados.
- **Nota de manutenção LaTeX:** desde a revisão didática de 16 de outubro de 2026, o miolo não utiliza tabelas flutuantes. Ainda assim, `src/leitura_marcada.tex` mantém o ajuste da variável interna `g__tag_float_sect_bool` (`latex-lab-testphase-float` 2026-09-09 v0.81p) como proteção contra floats futuros. Ao atualizar o TeX Live, revalide essa linha, repita o teste estrutural e migre para uma opção pública quando disponível.

---

## Estrutura do repositório

```text
.
├── AGENTS.md           # Regras editoriais, didáticas e técnicas
├── CHANGELOG.md        # Histórico de alterações (Keep a Changelog)
├── CITATION.cff        # Metadados de citação da apostila (CFF 1.2.0)
├── LICENSE             # Licença CC BY-NC-ND 4.0 e exceções de terceiros
├── README.md           # Documentação principal
├── assets/             # Logos vetoriais oficiais do PRÓ-ENEM (SVG escuro e claro)
├── latexmkrc           # Configuração de build (saída em build/ e versão via tag Git)
├── reports/            # Auditorias e revisões didáticas
└── src/
    ├── main.tex               # Ponto de entrada da versão de impressão
    ├── leitura_marcada.tex    # Ponto de entrada da versão marcada (LuaLaTeX)
    ├── conteudo.tex           # Ordem compartilhada de pré-textuais e partes
    ├── acessibilidade.tex     # Cabeçalhos semânticos e suporte às descrições
    ├── classes/               # Classe LaTeX local (abntex2UFMT)
    ├── figuras/               # Estilo compartilhado dos diagramas TikZ
    ├── pre-textuais/          # Capa, contracapa, direitos autorais, prefácio, agradecimentos e guia de uso (como-usar.tex)
    ├── partes/                # Miolo oficial da apostila (editar aqui)
    └── capitulos/             # Acervo histórico somente para leitura (não usar como base)
```

---

## Autores, licença e distribuição

**Autores:** Bruno Martins Mendes Vieira, Gustavo Costa Queiroz e Hilton Elpídio Pereira Cardoso  
**Vinculação institucional:** Projeto de Extensão PRÓ-ENEM, Curso de Física – Licenciatura, Universidade Federal de Mato Grosso (UFMT).

- **Licença ([`LICENSE`](LICENSE) e [`src/pre-textuais/direitos-autorais.tex`](src/pre-textuais/direitos-autorais.tex)):** salvo indicação em contrário, o conteúdo autoral desta obra (textos didáticos, exemplos, diagramas originais, atividades autorais e comentários de gabarito) é distribuído sob a licença **Creative Commons Atribuição-NãoComercial-SemDerivações 4.0 Internacional ([CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.pt-br))**. O arquivo [`LICENSE`](LICENSE) traz o texto legal oficial completo e delimita as exceções de terceiros: a classe `src/classes/abntex2UFMT.cls` (derivada de `abntex2.cls`, sob LPPL 1.3+), os logos do PRÓ-ENEM (`assets/logo-proenem*.svg` e `src/figuras/logo-proenem-claro.png`) e os materiais citados e adaptados no capítulo 38 (ENEM/Inep, PUC-Rio, INMET, UHE Manso, OpenStax, paleta do `figures4papers` e a citação curta do filme *O Conde de Monte Cristo*, de 2002).
- **Como citar:** os metadados bibliográficos padronizados ficam em [`CITATION.cff`](CITATION.cff) (também acessíveis pelo botão **Cite this repository** no GitHub).
- **Acesso aos PDFs:** as duas edições compiladas (`main.pdf` para leitura e impressão e `leitura_marcada.pdf` com marcação estrutural) são distribuídas gratuitamente em [https://github.com/brunomartinsmv/livro-proenem/releases](https://github.com/brunomartinsmv/livro-proenem/releases).
- **Gabarito e impressão:** a entrega padrão do projeto é em formato digital (PDF gratuito), mantendo o gabarito comentado junto ao material do estudante por ser essencial ao estudo autônomo. Não há tiragem física financiada definida até o momento; quando houver impressão por iniciativa do estudante, do docente ou de futura verba do projeto, recomenda-se a divisão em **2 volumes** em A4 (Volume 1: pré-textuais e Partes I–IV; Volume 2: Partes V–VIII), já que a obra ultrapassa 260 páginas.
