#!/bin/bash
# ./sheet.sh out.jpg cols shot shot:u ..  (a shot without time gives 30% and 85% of it)
o=$1; c=$2; shift 2; q=$(python3 - "$@" <<'P'
import sys
L={l.split()[0]:float(l.split()[2]) for l in open('shots.txt')}; print(','.join(a if ':' in a else '%s:%.2f,%s:%.2f'%(a,.3*L[a],a,.87*L[a]) for a in sys.argv[1:]))
P
); python3 film.py still $q $o $c
