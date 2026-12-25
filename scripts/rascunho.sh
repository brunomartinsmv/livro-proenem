#!/usr/bin/env bash
# Compila uma parte do livro sem as outras, para conferir uma edição em andamento.
# Uso: scripts/rascunho.sh mecanica [--marcada]
set -euo pipefail
cd "$(dirname "$0")/.."

parte="${1:-}"
if [[ -z "$parte" || ! -f "src/partes/$parte.tex" ]]; then
    echo "Uso: scripts/rascunho.sh PARTE [--marcada]" >&2
    echo "Partes: $(basename -a -s .tex src/partes/*.tex | tr '\n' ' ')" >&2
    exit 2
fi

fonte=src/main.tex motor=-pdf nome="rascunho-$parte"
if [[ "${2:-}" == "--marcada" ]]; then
    fonte=src/leitura_marcada.tex motor=-lualatex nome="rascunho-$parte-marcada"
fi

mkdir -p build

# Referências a outras partes aparecem como "??"; por isso não usa -Werror.
latexmk "$motor" -halt-on-error -interaction=nonstopmode -jobname="$nome" \
    -usepretex="\\def\\parterascunho{$parte}" "$fonte" > "build/$nome.out" 2>&1 || {
    tail -40 "build/$nome.out" >&2
    exit 1
}
echo "build/$nome.pdf"
