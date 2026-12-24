# Fontes da apostila

- [`main.tex`](main.tex) configura a edição de impressão com a classe local `classes/abntex2UFMT.cls`.
- [`leitura_marcada.tex`](leitura_marcada.tex) configura a edição com marcação estrutural, compilada com LuaLaTeX.
- [`conteudo.tex`](conteudo.tex) define a ordem dos pré-textuais, do sumário e das partes para as duas edições.
- [`partes/`](partes/) reúne o miolo oficial, organizado por áreas. Edite aqui o texto didático.
- [`pre-textuais/`](pre-textuais/) reúne a capa, o prefácio e as demais páginas introdutórias.
- [`capitulos/`](capitulos/) é um acervo histórico de leitura.
- [`acessibilidade.tex`](acessibilidade.tex) define os comandos auxiliares de marcação de tabelas e de descrição de figuras.
- [`classes/`](classes/) guarda a classe LaTeX local (`abntex2UFMT.cls`) usada pela edição de impressão.
- [`figuras/`](figuras/) reúne o estilo compartilhado dos diagramas TikZ (`estilo.tex`) e as imagens usadas na apostila.

O sumário mostra partes, capítulos e seções. Os comandos de compilação das duas edições estão no [README principal](../README.md#como-compilar).
