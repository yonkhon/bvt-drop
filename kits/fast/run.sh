#!/bin/bash
# draws every missing picture with two processes in the background; ./run.sh again goes on where it stopped.  Progress: tail -n 1 r0.log r1.log ; ls fr | grep -c jpg
cd "$(dirname "$0")"; pkill -f "film.py render" 2>/dev/null; sleep 1; for p in 0 1; do setsid nohup python3 film.py render $p 2 > r$p.log 2>&1 < /dev/null & done; sleep 1; echo started
