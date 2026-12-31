#!/usr/bin/env bash
set -euo pipefail

if [ $# -lt 2 ]; then
  echo "Uso: ./new_lab.sh <machine|sherlock|project> <nombre>"
  exit 1
fi

KIND="$1"
NAME="$2"
SLUG="$(echo "$NAME" | tr '[:upper:]' '[:lower:]' | tr ' ' '-')"

case "$KIND" in
  machine)
    DEST="machines/$SLUG"
    TPL="templates/writeup-machine.md"
    ;;
  sherlock)
    DEST="sherlocks/$SLUG"
    TPL="templates/writeup-sherlock.md"
    ;;
  project)
    DEST="projects/$SLUG"
    TPL="templates/project-readme.md"
    ;;
  *)
    echo "Tipo inválido: usa machine, sherlock o project"
    exit 1
    ;;
esac

mkdir -p "$DEST/evidencias" "$DEST/scripts"
if [ ! -f "$DEST/README.md" ]; then
  sed "s/\[Nombre.*\]/$NAME/g" "$TPL" > "$DEST/README.md"
fi
echo "Creado: $DEST"
