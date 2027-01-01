#!/bin/sh
# Fetches what make.py checks the Welsh against, and the voice that make-voice.py speaks with. Usage: sh source/cy/get-sources.sh [folder]   (default /home/claude/cy/src)
set -e
D="${1:-/home/claude/cy/src}";mkdir -p "$D";cd "$D"
[ -d CyTag ] || git clone --depth 1 https://github.com/CorCenCC/CyTag
[ -d apertium-cym-eng ] || git clone --depth 1 https://github.com/apertium/apertium-cym-eng
if [ ! -d cv ];then git clone --depth 1 --filter=blob:none --sparse https://github.com/common-voice/common-voice cv;(cd cv && git sparse-checkout set server/data/cy);fi
V=vits-piper-cy_GB-bu_tts-medium
if [ ! -d $V ];then curl -fsSL -o $V.tar.bz2 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$V.tar.bz2;tar xjf $V.tar.bz2;rm $V.tar.bz2;fi
