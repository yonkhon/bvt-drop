"""Timeline of 'Saving a life pays one million dollars': voice.json already holds film times (prep_ml.py)."""
import json, os, re
_D = os.path.dirname(os.path.abspath(__file__)); _j = json.load(open(os.path.join(_D, 'voice.json'))); RAW = [tuple(w) for w in _j['words']]; MK = _j['marks']
def key(w): return re.sub(r'^[.…"“”\'(\[]+|[.,!?…:;"“”\')\]—-]+$', '', w).lower()
K = [key(w[0]) for w in RAW]
def idx(phrase, n=0):
    p = [key(x) for x in phrase.split()]; h = [i for i in range(len(K) - len(p) + 1) if K[i:i + len(p)] == p]; return h[n]
def g(t): return t
def gap(name): return tuple(MK[name])
N = RAW; F_ = RAW
def at(phrase, n=0): return F_[idx(phrase, n)][1]
def ate(phrase, n=0): return F_[idx(phrase, n) + len(phrase.split()) - 1][2]
wt = at
SIDE_AT = MK['side']; SIDE_END = ate('pushed me') if 'side2' in MK else SIDE_AT + MK['side_len']; SIDE_LEN = SIDE_END - SIDE_AT; SM = MK.get('side2', SIDE_AT + SIDE_LEN * .52) - .05
VEND = MK['end']; HOLD = .95; CUT = round((VEND + HOLD) * 30) / 30; OUT_LEN = 2.0; TOTAL = CUT + OUT_LEN
if __name__ == '__main__': print('VEND', round(VEND, 2), 'CUT', round(CUT, 2), 'TOTAL', round(TOTAL, 2), 'side', round(SIDE_AT, 2), round(SM, 2), round(SIDE_END, 2))
