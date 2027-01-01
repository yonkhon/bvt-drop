#!/bin/bash
# join the shots + outro + mix.wav -> $1
set -e
cd "$(dirname "$0")"; OUT=${1:-Million.mp4}
python3 - <<'PY'
import sys; sys.argv=['x','y']
import film_ml as F, os
L=[f"scenes/{s['name']}.mp4" for s in F.SH]; miss=[p for p in L if not os.path.exists(p)]
assert not miss, miss
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in L+['scenes_o/outro.mp4']))
PY
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i list.txt -c copy joined.mp4
M=$(ffmpeg -hide_banner -nostats -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json -f null - 2>&1 | tail -12)
get(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i joined.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=9:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart out.tmp.mp4
mv out.tmp.mp4 "$OUT"
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,width,height,nb_frames,r_frame_rate -of compact "$OUT"
