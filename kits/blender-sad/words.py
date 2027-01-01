"""The clock of the film: voice.json holds film times (prep.py). at(phrase, n) = when the n-th time these words start, ate() = when they end, MK[name] = (start, end) of another voice's clip."""
import json, os, re
_D = os.path.dirname(os.path.abspath(__file__)); _j = json.load(open(os.path.join(_D, 'voice.json'))); RAW = [tuple(w[:3]) for w in _j['words']]; WHO = [w[3] if len(w) > 3 else 'jake' for w in _j['words']]; MK = _j['marks']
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
VEND = MK['end']; HOLD = .42; CUT = __import__('cfg').__dict__.get('LENGTH') or round((VEND + HOLD) * 24) / 24; TOTAL = CUT
if __name__ == '__main__': print('VEND', round(VEND, 2), 'CUT', round(CUT, 2), 'TOTAL', round(TOTAL, 2), MK)
