#!/bin/bash
# ./check.sh "Name.mp4": length, size, loudness, black or frozen pictures (short output)
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$1"; ffmpeg -hide_banner -nostats -i "$1" -vf "blackdetect=d=0.1,freezedetect=n=-60dB:d=0.4" -af ebur128=peak=true:framelog=quiet -f null - 2>&1 | grep -E "black_start|freeze_(start|duration)|I: |Peak: "
