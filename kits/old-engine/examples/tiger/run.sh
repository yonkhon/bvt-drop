#!/bin/bash
cd "$(dirname "$0")"
A=$(sed -n 1p halves.txt); B=$(sed -n 2p halves.txt)
python3 film_t.py render "$A" > r1.log 2>&1 &
python3 film_t.py render "$B" > r2.log 2>&1 &
wait; ls scenes/*.mp4 | wc -l; grep -v frames r1.log r2.log | tail -5
