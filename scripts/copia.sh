#!/usr/bin/env bash
set -euo pipefail              # para no primeiro erro

origem="${1:?informe a pasta}"
destino="$HOME/copias"
mkdir -p "$destino"

arquivo="$destino/$(basename "$origem")-$(date +%F).tar.gz"
tar -czf "$arquivo" "$origem"
echo "Copiado para $arquivo"
