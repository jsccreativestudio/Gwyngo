#!/bin/sh
# What the Spanish is checked against. Run: sh source/es/get-sources.sh [folder]
S="${1:-/home/claude/es}";mkdir -p "$S";cd "$S"
for f in es-en.data es_allforms.csv sentences.tsv;do [ -s $f ] || curl -sSfLO https://raw.githubusercontent.com/doozan/spanish_data/master/$f;done
pip install --break-system-packages -q silabeador
