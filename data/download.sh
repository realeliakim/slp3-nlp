#!/usr/bin/env bash
set -e
mkdir -p "$(dirname "$0")/raw" && cd "$(dirname "$0")/raw"
git clone --depth 1 https://github.com/openscriptures/morphhb.git
git clone --depth 1 https://github.com/morphgnt/sblgnt.git