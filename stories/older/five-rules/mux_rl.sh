#!/bin/bash
# join the shots + outro + master.wav (mix.wav brought to -14 LUFS with a limiter at -2.4 dB) -> $1
set -e
cd "$(dirname "$0")"; OUT=${1:-Rules.mp4}
python3 - <<'PY'
import sys; sys.argv=['x','y']
import film_rl as F, os
L=[f"scenes/{s['name']}.mp4" for s in F.SH]; miss=[p for p in L if not os.path.exists(p)]
assert not miss, miss
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in L+['scenes_o/outro.mp4']))
PY
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i list.txt -c copy joined.mp4
ffmpeg -hide_banner -loglevel error -y -i joined.mp4 -i master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out.tmp.mp4
mv out.tmp.mp4 "$OUT"
