#!/bin/bash
# up.sh file uploadId 'signed url with \00xx escapes'
F=$1; N=$(wc -c <"$F"); U=$(printf "%b" "$3")
X=$(curl -q -sS -g -m 60 -o /dev/null -D - -X POST -H "x-goog-resumable: start" -H "x-upload-content-type: video/mp4" -H "x-upload-content-length: $N" -H "Content-Length: 0" "$U" | tr -d '\r' | grep -i '^location:' | tail -1 | sed 's/^[^:]*: *//')
[ -n "$X" ] || { echo "no session"; exit 1; }
curl -q -sS -g -o /dev/null -w "%{http_code}\n" -X PUT -T "$F" "$X"
