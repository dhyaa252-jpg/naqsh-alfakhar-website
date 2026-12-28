#!/bin/bash
# After layers.py: every catalogue and website picture, the PDF, the flip-book pages, the moving files, then the pages.   Usage: bash flip.sh <layers folder>
set -e; L=$(realpath "$1"); cd "$(dirname "$0")/.."; python3 scenes/stills.py "$L"
node catalogue.mjs --backdrops & node catalogue.mjs & wait
python3 scenes/liveimg.py "$L" catalogue/bg & J=$!
T=$(mktemp -d); pdftoppm -r 130 -jpeg -jpegopt quality=95 ../united-flowers/assets/united-flowers-catalogue.pdf $T/p
python3 - $T <<'PY'
import sys,glob; from PIL import Image; from multiprocessing import Pool
def one(a): Image.open(a[1]).convert('RGB').resize((900,1273),Image.LANCZOS).save(f'../united-flowers/assets/cat/{a[0]:02d}.webp',quality=80,method=6)
f=list(enumerate(sorted(glob.glob(sys.argv[1]+'/*.jpg')),1)); Pool(3).map(one,f); print(len(f),'flip-book pages')
PY
wait $J; node build.mjs
