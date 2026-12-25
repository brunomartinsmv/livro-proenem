# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Add `scripts/rascunho.sh` to compile a single part of the book while editing, without building the other parts.

## [1.1.0] - 2026-12-24

### Added

- Add static GitHub Pages landing page (`site/index.html`, `site/styles.css`, `site/script.js`, `site/assets/`) with direct link to the latest Release main PDF (`main.pdf`), animated 8-part accordion listing all 38 numbered chapters, accessible-edition status ("Em breve" pending manual screen-reader validation) and print guidance, citation snippets (ABNT and BibTeX), Open Graph metadata, authors, CC BY-NC-ND 4.0 license details and PRÓ-ENEM UFMT Instagram footer link, plus deployment workflow (`.github/workflows/publicar-pages.yml`).

### Changed

- Introduce quantities, symbols and a concrete example before the equations for Ohm's second law, Hooke's law and the refractive index.
- Make the compile and release workflows fail on undefined references or citations, duplicate labels and missing characters (`latexmk -Werror`), and validate the structure of the tagged PDF before publishing.
- Align `CITATION.cff` author `family-names` (`Vieira`, `Queiroz`, `Cardoso`) with the ABNT citation convention.

### Fixed

- Remove the answer and ready-made conclusions from the alternative text of the U×i graph in chapter 20.
- Align the circuit-breaker definition, the kitchen question in chapter 21 and its answer commentary with the concept of rated current.

## [1.0.0] - 2026-12-15

### Added

- Initial edition of *Física Básica: Apostila de apoio ao PRÓ-ENEM* (UFMT), organized into 8 parts and 38 chapters with an in-book usage guide (`src/pre-textuais/como-usar.tex`), 369 body activities (62 blocks, including 56 ENEM-style multiple-choice items), 34 closing question occurrences (including a 12-item final mock exam), commented answer keys, 59 native TikZ diagrams, and Chapter 38 (*Fontes e rastreabilidade*).
- Dual LaTeX build system sharing `src/conteudo.tex`: print edition in ABNT margins (`src/main.tex` -> `build/main.pdf`) and structurally tagged LuaLaTeX edition with figure descriptions, table headers and associated MathML (`src/leitura_marcada.tex` -> `build/leitura_marcada.pdf`), plus structural inspection script (`reports/auditoria_integral_2026-10-10/testar_estrutura_pdf.py`).
- Automatic Git-tag versioning in `latexmkrc` (`build/versao.tex`, with fallback `em desenvolvimento` when built without Git/tag) feeding `src/pre-textuais/direitos-autorais.tex` and `src/pre-textuais/contracapa.tex`.
- GitHub Actions workflows for continuous compilation on pull requests and `main` (`.github/workflows/compilar-apostila.yml`) and automatic Release publishing with both PDFs attached on `vX.Y.Z` tags (`.github/workflows/publicar-release.yml`).
- Official CC BY-NC-ND 4.0 legal text with third-party exceptions (`LICENSE`), repository documentation (`README.md`), editorial guidelines (`AGENTS.md`), citation metadata (`CITATION.cff`, CFF 1.2.0), and official PRÓ-ENEM UFMT logos (`assets/` and `src/figuras/`).

[unreleased]: https://github.com/brunomartinsmv/livro-proenem/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/brunomartinsmv/livro-proenem/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/brunomartinsmv/livro-proenem/releases/tag/v1.0.0
