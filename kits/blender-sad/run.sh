#!/bin/bash
# draws every missing picture with two processes; run it in the background, start it again if it was stopped
cd "$(dirname "$0")"
for p in 0 1; do THR=1 python3 film.py render ${W:-540} ${SPP:-8} $p 2 > r$p.log 2>&1 & done; wait
