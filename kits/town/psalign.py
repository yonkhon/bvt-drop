"""offline word timing: python3 psalign.py audio script.txt out.json  (pocketsphinx forced alignment; script.txt = the spoken words, no [tags])
A name or made-up word that is not in the dictionary: put its sounds into LTS below (ARPAbet), or the times around it drift."""
import sys, re, json, subprocess, numpy as np
from pocketsphinx import Decoder, Config
audio, script, out = sys.argv[1:4]
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', audio, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
words = open(script).read().split(); d = Decoder(lm=None, loglevel='ERROR', beam=1e-60, wbeam=1e-40, pbeam=1e-60)
norm = [re.sub(r"[^a-z']", '', w.lower()).strip("'") for w in words]
LTS = {"dex's": "D EH K S IH Z", "mia's": "M IY AH Z", "dex": "D EH K S", "mia": "M IY AH", "ha": "HH AA", "henhouse": "HH EH N HH AW S", "dummy": 'D AH M IY', "hana": 'HH AA N AH', "i'd": 'AY D', "she'd": 'SH IY D', "snowball": 'S N OW B AO L', "snowed": 'S N OW D', "freezer": 'F R IY Z ER', "nora": 'N AO R AH', "mira": 'M IY R AH', "everyone's": 'EH V R IY W AH N Z', "whose": 'HH UW Z', "umbrella": 'AH M B R EH L AH', "mum": 'M AH M', "rico's": 'R IY K OW Z', 'streetlight': 'S T R IY T L AY T', 'matchstick': 'M AE CH S T IH K', 'warden': 'W AO R D AH N', 'gulp': 'G AH L P', 'emma': 'EH M AH', 'rico': 'R IY K OW', 'mailman': 'M EY L M AH N', 'gonna': 'G AH N AH', 'jake': 'JH EY K', 'eleven': 'IH L EH V AH N', 'scooter': 'S K UW T ER', 'bunker': 'B AH NG K ER', 'twothousandseven': 'T UW TH AW Z AH N D S EH V AH N', 'victor': 'V IH K T ER', "would've": 'W UH D AH V', 'shoved': 'SH AH V D', 'subway': 'S AH B W EY'}
LTS.update({"neighbour": "N EY B ER", "reels": "R IY L Z", "reel": "R IY L", "baker": "B EY K ER", "ding": "D IH NG"})
for w in set(norm):
    if d.lookup_word(w) is None:
        d.add_word(w, LTS.get(w, 'AH'), True); print('added', w, LTS.get(w))
d.set_align_text(' '.join(norm)); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
seg = [(s.word, s.start_frame / 100, (s.end_frame + 1) / 100) for s in d.seg() if s.word not in ('<s>', '</s>', '<sil>', '(NULL)') and not s.word.startswith('<')] if d.hyp() else []
seg = [(re.sub(r'\(\d+\)$', '', w), a, b) for w, a, b in seg]
print(len(words), len(seg)); assert len(seg) == len(words), 'alignment failed'
json.dump(dict(words=[dict(text=w, start=a, end=b, type='word') for w, (_, a, b) in zip(words, seg)]), open(out, 'w'))
