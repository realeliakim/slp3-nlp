#!/usr/bin/env bash
set -e
mkdir -p "$(dirname "$0")/raw" && cd "$(dirname "$0")/raw"
git clone --depth 1 https://github.com/openscriptures/morphhb.git   # hebraico (OSHB)
git clone --depth 1 https://github.com/morphgnt/sblgnt.git          # grego do NT (MorphGNT)
# LXX de Swete: pegue o link atual no painel biblicalhumanities.github.io/dashboard