# Classes LaTeX

Esta pasta guarda a classe LaTeX local usada pela apostila. O arquivo `abntex2UFMT.cls` fica versionado para que o projeto possa ser compilado sem depender de uma instalação manual dessa classe em cada máquina.

O arquivo principal declara os caminhos de busca antes de carregar a classe, de modo que a compilação funcione a partir da raiz do repositório ou de dentro de `src/`:

```tex
\makeatletter
\def\input@path{{classes/}{src/classes/}{src/}}
\makeatother
\documentclass[12pt,openright,oneside,a4paper,brazil]{abntex2UFMT}
```

Não altere a classe sem testar a compilação completa da apostila.
