"""offline word timing: python3 psalign.py audio script.txt out.json  (pocketsphinx forced alignment; script.txt = the spoken words)"""
import sys, re, json, subprocess, numpy as np
from pocketsphinx import Decoder, Config
audio, script, out = sys.argv[1:4]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', audio, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
words = open(script).read().split(); d = Decoder(lm=None, loglevel='ERROR', beam=1e-60, wbeam=1e-40, pbeam=1e-60)
norm = [re.sub(r"[^a-z']", '', w.lower()).strip("'") for w in words]
LTS = {'twothousandseven': 'T UW TH AW Z AH N D S EH V AH N', 'victor': 'V IH K T ER', "would've": 'W UH D AH V', 'shoved': 'SH AH V D', 'subway': 'S AH B W EY'}
for w in set(norm):
    if d.lookup_word(w) is None:
        d.add_word(w, LTS.get(w, 'AH'), True); print('added', w, LTS.get(w))
d.set_align_text(' '.join(norm)); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
seg = [(s.word, s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>', '(NULL)') and not s.word.startswith('<')] if d.hyp() else []
seg = [(re.sub(r'\(\d+\)$', '', w), a, b) for w, a, b in seg]
print(len(words), len(seg)); assert len(seg) == len(words), 'alignment failed'
json.dump(dict(words=[dict(text=w, start=a, end=b, type='word') for w, (_, a, b) in zip(words, seg)]), open(out, 'w'))
