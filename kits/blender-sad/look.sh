#!/bin/bash
# ./look.sh out.jpg name:seconds,name:seconds,..  -> small test pictures of up to 8 moments, side by side (two processes)
cd "$(dirname "$0")"; IFS=, read -ra Q <<< "$2"; n=$(( (${#Q[@]} + 1) / 2 )); a=$(IFS=,; echo "${Q[*]:0:n}"); b=$(IFS=,; echo "${Q[*]:n}")
THR=1 python3 film.py still "$a" 270 8 2>&1 | grep -E "^[a-z][a-z0-9_]*:|Error:" & [ -n "$b" ] && THR=1 python3 film.py still "$b" 270 8 2>&1 | grep -E "^[a-z][a-z0-9_]*:|Error:"; wait
python3 post.py still "$2" && python3 sheet.py "$1" "$2" 4 ${3:-400}
