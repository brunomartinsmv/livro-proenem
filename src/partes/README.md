# Partes da apostila

Esta pasta guarda o miolo principal da apostila, organizado por grandes partes da matriz de referência de Física.

Cada arquivo que define uma parte deve começar com `\part{...}` e reunir os capítulos daquela área. O arquivo `src/conteudo.tex` inclui as partes na ordem final do livro e é compartilhado pelas versões de impressão e com marcação estrutural. O fechamento inclui o gabarito das atividades do miolo a partir de `gabarito_miolo_atividades.tex`.

Capítulos ainda podem receber ampliações, exemplos e figuras, mas o miolo oficial não deve depender de texto fictício para manter o PDF navegável.

## Arquivos

- `fundamentos.tex`: ferramentas básicas, grandezas, unidades, prefixos do SI, notação científica, gráficos e vetores.
- `mecanica.tex`: cinemática, leis de Newton, forças no cotidiano, impulso, movimento circular, equilíbrio, torque e hidrostática.
- `energia.tex`: trabalho, potência, energia mecânica, conservação e rendimento.
- `gravitacao.tex`: força peso, gravitação universal, leis de Kepler, marés e modelos de Universo.
- `eletricidade_magnetismo.tex`: eletrostática, potencial, lei de Ohm, circuitos, potência, consumo de energia e magnetismo.
- `ondas_optica_radiacao.tex`: ondulatória, som, espelhos, lentes, instrumentos ópticos, ondas eletromagnéticas, efeito fotoelétrico e radioatividade.
- `termologia.tex`: temperatura, calor, dilatação, gases ideais, leis da Termodinâmica e clima.
- `fechamento.tex`: revisão por competências, lista de fórmulas comentada, questões integradoras no estilo ENEM, gabarito comentado e rastreabilidade.
- `gabarito_miolo_atividades.tex`: gabarito comentado das atividades do miolo, incluído por `fechamento.tex` (não inicia uma nova parte).
