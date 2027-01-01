#!/bin/bash
# scenes + mix.wav -> Story.mp4: everything before the outro 1.15x (pitch kept), outro at normal speed, -14 LUFS, the picture encoded once
set -e
cd "$(dirname "$0")"; export PYTHONHASHSEED=0
python3 - <<'PY'
import sys; sys.argv=['x','none']
import film_sling, story, words_sling as W, os
L=[f"scenes/{s['name']}.mp4" for s in story.SH]; miss=[p for p in L if not os.path.exists(p)]; assert not miss, miss
open('list.txt','w').write(''.join(f"file '{p}'\n" for p in L)); f=round([s['t0'] for s in story.SH if s['name']=='s46'][0]*30); open("cut.txt","w").write(f"{f} {f/30:.6f}\n")
PY
read FR CT < cut.txt; K=1.15
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy joined.mp4
ffmpeg -v error -y -i mix.wav -filter_complex "[0:a]atrim=0:$CT,asetpts=PTS-STARTPTS,atempo=$K[a];[0:a]atrim=$CT:$(python3 -c "print($CT+2)"),asetpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=0:a=1[o]" -map "[o]" -c:a pcm_s16le fast.wav
M=$(ffmpeg -hide_banner -nostats -i fast.wav -af loudnorm=I=-14:TP=-1.2:LRA=11:print_format=json -f null - 2>&1 | tail -12); get(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i joined.mp4 -i fast.wav -filter_complex "[0:v]split[p][q];[p]trim=end_frame=$FR,setpts=(PTS-STARTPTS)/$K,fps=30[m];[q]trim=start_frame=$FR,setpts=PTS-STARTPTS,fps=30[n];[m][n]concat=n=2:v=1:a=0,format=yuv420p[v];[1:a]loudnorm=I=-14:TP=-1.2:LRA=11:measured_I=$(get input_i):measured_TP=$(get input_tp):measured_LRA=$(get input_lra):measured_thresh=$(get input_thresh):offset=$(get target_offset):linear=true,aresample=48000[a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart Story.tmp.mp4
mv Story.tmp.mp4 Story.mp4; ffprobe -v error -show_entries format=duration,size,bit_rate:stream=codec_name,width,height,nb_frames -of compact Story.mp4
