#!/bin/bash
# ./redo.sh shot shot ..  deletes the pictures of these shots and draws them again
cd "$(dirname "$0")"; for n in "$@"; do python3 - "$n" <<'P'
import sys, os
for l in open('shots.txt'):
    a, b, c = l.split()
    if a == sys.argv[1]:
        for f in range(int(round(float(b) * 30)), int(round((float(b) + float(c)) * 30))): [os.path.exists(f'fr/{f:05d}.{e}') and os.remove(f'fr/{f:05d}.{e}') for e in ('jpg', 'json')]
P
done; ./run.sh
