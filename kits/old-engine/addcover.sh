#!/bin/bash
# append the cover as the last 3 frames: ./addcover.sh in.mp4 cover.png out.mp4 ; prints thumbnailOffset (ms) for Buffer
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
ffmpeg -hide_banner -loglevel error -y -i "$1" -loop 1 -framerate 30 -t 0.1 -i "$2" -f lavfi -t 0.1 -i anullsrc=r=48000:cl=stereo \
 -filter_complex "[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p[c];[0:v][0:a][c][2:a]concat=n=2:v=1:a=1[v][a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$3.tmp.mp4"
mv "$3.tmp.mp4" "$3"
python3 -c "print(int(round(($D+0.04)*1000)))"
