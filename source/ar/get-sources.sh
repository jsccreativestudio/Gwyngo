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
# The Lebanese sources (see lbsrc.py), the voice and the listener (see make-voice.py). The folders are named owner_repository.
L="${2:-/home/claude/lb/src}";mkdir -p "$L" "$L/../asr";cd "$L"
for r in GU-CLASP/shami-corpus christios/annotated-shami-corpus ufal/IWSLT2024_Levantine_Arabic_data CAMeL-Lab/maknuune_lexicon stephengibbons0303-droid/levantine_verbs;do
 d=$(echo $r|tr / _);[ -d "$d" ] || git clone --depth 1 https://github.com/$r "$d";done
[ -d wikipron ] || git clone --depth 1 --filter=blob:none --sparse https://github.com/CUNY-CL/wikipron wikipron;(cd wikipron;git sparse-checkout set data/scrape/tsv)
G=https://github.com/k2-fsa/sherpa-onnx/releases/download
v=sherpa-onnx-supertonic-3-tts-int8-2026-05-11;[ -d $v ] || curl -sSL $G/tts-models/$v.tar.bz2|tar xj
a=sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-int8-2025-11-12;[ -d ../asr/$a ] || curl -sSL $G/asr-models/$a.tar.bz2|tar xj -C ../asr
