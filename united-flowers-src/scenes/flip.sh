#!/bin/bash
# After the layers are rendered: backdrops for the flip book, small web files, PDF, flip-book pages, website pages
# Usage: bash flip.sh <layers folder>
set -e; L=$(realpath "$1"); cd "$(dirname "$0")/.."; mkdir -p catalogue/bg
python3 - "$L" <<'PY'
import sys,glob,os; from PIL import Image
for f in glob.glob(sys.argv[1]+'/*-bg.png'):
    n=os.path.basename(f)[:-7]
    if os.path.exists(f'catalogue/{n}.jpg'): Image.open(f).convert('RGB').save(f'catalogue/bg/{n}.jpg',quality=95)
PY
node catalogue.mjs --backdrops; node catalogue.mjs
python3 scenes/liveimg.py "$L" catalogue/bg & J=$!
T=$(mktemp -d); pdftoppm -r 130 -jpeg -jpegopt quality=95 ../united-flowers/assets/united-flowers-catalogue.pdf $T/p
python3 - $T <<'PY'
import sys,glob; from PIL import Image; from multiprocessing import Pool
def one(a): Image.open(a[1]).convert('RGB').resize((900,1273),Image.LANCZOS).save(f'../united-flowers/assets/cat/{a[0]:02d}.webp',quality=80,method=6)
f=list(enumerate(sorted(glob.glob(sys.argv[1]+'/*.jpg')),1)); Pool(3).map(one,f); print(len(f),'flip-book pages')
PY
wait $J; node build.mjs
