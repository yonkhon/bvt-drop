#!/bin/bash
# join rendered shots + mix.wav -> $1 (default The_Reflection.mp4)
set -e
cd "$(dirname "$0")"
OUT=${1:-out.mp4}
python3 -c "
from film5 import SH
open('list.txt','w').write(''.join(f\"file 'scenes/{s['name']}.mp4'\n\" for s in SH))"
ffmpeg -hide_banner -loglevel error -y -f concat -safe 0 -i list.txt -c copy joined.mp4
M=$(ffmpeg -hide_banner -nostats -i mix.wav -af loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json -f null - 2>&1 | tail -12)
get(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i joined.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.2:LRA=9:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart out.tmp.mp4
mv out.tmp.mp4 "$OUT"
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of compact "$OUT"
