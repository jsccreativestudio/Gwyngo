#!/bin/sh
# Fetches what make.py checks the Arabic against. Usage: sh source/ar/get-sources.sh [folder]   (default /home/claude/ar/src)
set -e
D="${1:-/home/claude/ar/src}";mkdir -p "$D/pa";cd "$D"
npm pack @langle/ar@2026.1224.0 @langle/ar-en@2027.101.0
mkdir -p x_langle-ar x_langle-ar-en
tar xzf langle-ar-2*.tgz -C x_langle-ar;tar xzf langle-ar-en-*.tgz -C x_langle-ar-en
pip download --no-deps --no-binary :all: --no-build-isolation pyaramorph==0.2 || true
[ -f pyaramorph-0.2.tar.gz ] && tar xzf pyaramorph-0.2.tar.gz -C pa
[ -d doda ] || git clone --depth 1 https://github.com/darija-open-dataset/dataset doda
