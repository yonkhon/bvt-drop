#!/bin/bash
# concat scenes + mix.wav -> loudnorm -14 LUFS -> $1 (full speed);  then 1.15x speed-up (natural pitch, ACTIVE LESSON 1) before the outro -> Story.mp4
set -e
python3 - <<'PY'
import sys; sys.argv=['x','none']
__file__='film_volt.py'; exec(open('film_volt.py').read().replace("if __name__ == '__main__':","if False:"))
import story
open('list.txt','w').write(''.join(f"file 'scenes/{s['name']}.mp4'\n" for s in story.SH))
PY
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy joined.mp4
L=$(ffmpeg -hide_banner -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
II=$(echo "$L" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['input_i'],d['input_tp'],d['input_lra'],d['input_thresh'],d['target_offset'])")
set -- $II $1
ffmpeg -v error -y -i joined.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$1:measured_TP=$2:measured_LRA=$3:measured_thresh=$4:offset=$5:linear=true,aresample=44100" -c:a aac -ar 44100 -b:a 192k -shortest Story_full.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 Story_full.mp4); OS=$(python3 -c "print(round($D-2.0,3))")
ffmpeg -v error -y -i Story_full.mp4 -t $OS -c:v libx264 -crf 18 -preset veryfast -r 30 -c:a aac -ar 44100 -b:a 192k main.mp4
ffmpeg -v error -y -ss $OS -i Story_full.mp4 -c:v libx264 -crf 18 -preset veryfast -r 30 -c:a aac -ar 44100 -b:a 192k outro.mp4
SR=$(ffprobe -v error -select_streams a -show_entries stream=sample_rate -of csv=p=0 main.mp4)
ffmpeg -v error -y -i main.mp4 -filter_complex "[0:v]setpts=PTS/1.15,fps=30[v];[0:a]atempo=1.15,aresample=$SR[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset veryfast -c:a aac -ar 44100 -b:a 192k fast.mp4
printf "file 'fast.mp4'\nfile 'outro.mp4'\n" > fin.txt
ffmpeg -v error -y -f concat -safe 0 -i fin.txt -c:v libx264 -crf 19 -preset veryfast -c:a aac -ar 44100 -b:a 192k -movflags +faststart Story.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 Story.mp4
