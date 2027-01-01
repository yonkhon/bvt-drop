#!/bin/bash
# render shots in 2 parallel processes: ./run.sh "h01,h02,...,h09" "h10,...,h17"
cd "$(dirname "$0")"
python3 film7.py render "$1" > r1.log 2>&1 &
python3 film7.py render "$2" > r2.log 2>&1 &
wait; ls scenes/*.mp4 | wc -l; grep -v frames r1.log r2.log | tail -5
