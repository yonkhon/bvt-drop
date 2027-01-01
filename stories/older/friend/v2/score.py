"""Sound for 'FRIEND': voices + the original song (cut on its own beat) + rain and effects -> mix.wav, and mix_nomusic.wav for him.
Song map (74 bpm, bar 3.243 s): 0-12.96 one guitar | 12.96 drums join | 38.90 everything explodes | 71.33-77.5 one guitar again."""
import os, sys, math, json, re, subprocess, numpy as np
import snd, words as WT
from words import at, ate, MK
from snd import *
from scipy.io import wavfile
from scipy.signal import fftconvolve
TOTAL = WT.TOTAL; snd.init(TOTAL); NS = snd.NS; R = snd.R; NL = int(round(TOTAL * SR))
SHL = [(a, float(b), float(b) + float(c)) for a, b, c in re.findall(r'^(\w+) ([\d.]+) ([\d.]+)', open('shots.txt').read(), re.M)]; S = {a: b for a, b, c in SHL}; E_ = {a: c for a, b, c in SHL}
X = lambda x, t, g=1., p=0.: snd.place(snd.sfx, x, t, g, p) if t >= 0 else None
A = lambda x, t, g=1., p=0.: snd.place(snd.amb, x, t, g, p) if t >= 0 else None
def verb(x, d=1.4, g=.4): n = int(d * SR); ir = R.normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / SR * (5 / d)); ir = bf(ir, 'low', 3200); ir /= np.sqrt((ir ** 2).sum()); w = fftconvolve(x, ir).astype(np.float32); y = np.zeros(len(w), np.float32); y[:len(x)] = x; return y + g * w
def dec(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
# ---------------------------------------------------------------- the song, cut on its bars
song_ = dec('dl/song.mp3'); mus = np.zeros((NS, 2), np.float32); LOVE = S['s19']; HIT = 38.895; BAR = 3.243
def lay(t0, t1, s0, fi=.02, fo=.02):
    i, j = int(t0 * SR), min(NS, int(t1 * SR)); k = int(s0 * SR); x = song_[k:k + j - i].copy(); a, b = int(fi * SR), int(fo * SR); x[:a] *= np.linspace(0, 1, a)[:, None]; x[len(x) - b:] *= np.linspace(1, 0, b)[:, None]; mus[i:i + len(x)] += x
off = HIT - LOVE; lay(0, MK['hi'][0] - .10, off, .004, .30); lay(LOVE, S['s25'] + .10, HIT, .002, .12); q0 = 71.33 + (0 if True else 0); lay(S['s25'] + .02, TOTAL - (off + 4 * BAR), q0, .06, .25); lay(TOTAL - (off + 4 * BAR), TOTAL + .1, 0., .03, .004)
# how loud the song may be: (time, dB).  the voice ducks it further
AU = [(0, -9), (S['s02'], -9), (S['s07'], -9), (S['s10'], -11.5), (S['s16'], -11), (S['s17'], -12), (S['s18'], -12), (LOVE - .02, -12), (LOVE, -1.5), (S['s20'] - .1, -1.5), (S['s20'] + .3, -4.5), (S['s22'], -4.0), (ate('and he said hi'), -3.0), (ate('and he said hi') + .3, -.8), (S['s25'] - .1, -1.2), (S['s25'], -8), (S['s26r'], -7.5), (S['fa'], -8), (S['ra'], -7), (at('was everything') + .2, -4.5), (S['s30'] + .3, -7), (TOTAL, -8.5)]
mus *= (10 ** (np.interp(np.arange(NS) / SR, [a for a, b in AU], [b for a, b in AU]) / 20)).astype(np.float32)[:, None]
# ---------------------------------------------------------------- rain, seamless at the loop
def rain(d, dens=1.):
    n = int(d * SR); a = bf(noise(d), 'band', [900, 7000]) * .5 + bf(noise(d), 'low', 500) * .5; k = int(d * 90 * dens); x = np.zeros(n, np.float32)
    for t in R.uniform(0, d - .02, k): i = int(t * SR); m = min(500, n - i); f = R.uniform(1400, 5200); x[i:i + m] += (np.sin(2 * np.pi * f * np.arange(m) / SR) * np.exp(-np.arange(m) / SR * 420) * R.uniform(.1, .7)).astype(np.float32)
    return a + x
def wet(t0, t1, g=.10, fi=.12, fo=.12): d = t1 - t0; [A(rain(d) * env(int(d * SR), fi, fo), t0, g, p) for p in (-.7, .7)]
wet(0, E_['s02'], .105, .003, .10); wet(S['s11c'], E_['s12'], .10, .03); wet(S['s13'], E_['s13'], .03, .1); wet(S['s20'] + 1.0, S['s22'], .075, 1.2, .1); wet(S['s22'], E_['s24'], .10); wet(S['s25'], E_['s26'], .022); wet(S['fb'], E_['fb'], .10, .05, .05); wet(S['ra'], TOTAL, .105, .05, .003)
A(bf(noise(E_['s11b'] - S['s11b']), 'band', [250, 900]) * env(int((E_['s11b'] - S['s11b']) * SR), .1, .1), S['s11b'], .10)
# ---------------------------------------------------------------- the words landing
def land(t, g=.8, m=57): X(whoosh(.16), t - .13, .45 * g); X(impact(.8, 105, 34), t, .75 * g); X(knock(.12), t, .4 * g); X(bell(m2f(m), 1.2), t, .10 * g); X(crackfx(), t + .01, .12 * g)
land(.56 + .06, 1.); X(whoosh(.35), 0., .30, .4)
for i, q in enumerate((0, .20, .40, .60)): X(pop(620 + 170 * i), S['s03'] + .06 + q, .42, (-.4, .4)[i % 2])
A(murmur(1.7), S['s03'], .10); [X(step(.07, .8), S['s03'] + .1 + i * .22, .12, R.uniform(-.5, .5)) for i in range(7)]
c = at('my baby') - .02; X(rustle(.3), c - .35, .25); X(pop(1100), c, .40); X(slide(.25, 500, 900), c, .06); X(knock(.1), c - .1, .25)
def bark(f=430): t = tt(.13); return (np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.sin(np.pi * t / .13))) / SR) * np.sin(np.pi * t / .13) ** .6 + bf(noise(.13), 'band', [500, 2600]) * .35 * np.sin(np.pi * t / .13)).astype(np.float32)
z = S['s05']; X(bark(), z + .30, .22, -.4); X(bark(470), z + .52, .24, -.4); X(bark(450), at('guy', 0) + .42, .20, -.4); c = at('food') - .02; X(pop(520), c, .45); [X(step(.05, .7), z + .25 + i * .39, .18, -.4) for i in range(4)]
X(shimmer(1.2), S['s06'] + .1, .10); X(shimmer(.9), S['s06'] + .4, .06, .4); b = at("i'm friend") + .42; land(b, .95)
z = S['s05n']; X(pop(760), z + .30, .35, .3); X(rustle(.25), z + .1, .15, -.4); [X(step(.08, .9), z + .2 + i * .383, .20, .2) for i in range(6)]; X(pop(300), at('i never', 0) + .45, .22, -.3)

c = at('harder') + .03; X(whoosh(.18), c - .14, .35); X(rustle(.15), c - .05, .3); X(impact(.35, 120, 60), c, .30)
for i, n in enumerate(('s11a', 's11b', 's11c')): X(whoosh(.18), S[n] - .06, .22, (-.3, .3)[i % 2]); [X(step(.08, .9), S[n] + .12 + k * .436, .22 if i != 1 else .14, (-.2, .2)[k % 2]) for k in range(int((E_[n] - S[n]) / .436) + 1)]
c = at('coat') - .02; X(whoosh(.3), c - .18, .55); X(rustle(.45), c, .40, .3)
z = S['s13']; t0 = at('i stayed') - .1; t1 = at('days') + .25; [X(click(), t0 + (t1 - t0) * i / 9, .75) for i in range(1, 9)]; [X(rustle(.06), t0 + (t1 - t0) * i / 9, .25, .3) for i in range(1, 9)]
t = MK['mira'][0]; X(buzz(.10), t + 1.95, .05); X(buzz(.08), t + 2.2, .05); X(buzz(.14), t + 2.5, .05); X(rustle(.4), S['s14'] + .05, .15, .3)
z = S['s15']; g = at('good friend', 1) - .03; X(buzz(g - z), z, .05); X(riser(max(.3, g - z)), z, .12); X(pop(900), g, .4); X(shimmer(1.2), g, .16); X(bell(m2f(81), 1.), g, .10); X(bell(m2f(88), 1.), g + .09, .08)
z = S['s16']; j = at('all the way'); [X(step(.09, 1.), z + .08 + k * .2027, .30, (-.2, .2)[k % 2]) for k in range(14) if not (j - .05 < z + .08 + k * .2027 < j + .55)]; X(whoosh(.45), j - .02, .40); X(step(.14, 1.), j + .62, .55)
z = S['s17']; [X(step(.08, .9), at('a new guy') + .10 + k * .39, .22, .5 - .1 * k) for k in range(4)]; X(rustle(.25), z + .15, .15, -.3)
# ---------------------------------------------------------------- one word: it takes everything
X(revswell(.5), LOVE - .52, .20); X(impact(1.6, 95, 26), LOVE, 1.1); X(crackfx(), LOVE, .5); X(bf(noise(1.2), 'high', 5000) * np.exp(-tt(1.2) * 3.4), LOVE, .22); X(shimmer(1.4), LOVE + .05, .20); [X(heartbeat(), LOVE + .35 + i * .81, .30) for i in range(2)]
g = at("that's all") + .1; X(glass(.7), g, .16); X(impact(.4, 90, 45), g, .3)
z = S['s21']; d = (E_['s21'] - z) / 6; [(X(whoosh(.14), z + d * i - .05, .35), X(knock(.07), z + d * i, .45), X(click(), z + d * i, .7)) for i in range(6)]
X(laugh(.8, 5), S['s22'] + .55, .06, -.4); [X(step(.08, .8), S['s23'] + .1 + k * .524, .13, .3) for k in range(5)]; [X(heartbeat(), S['s24'] + .15 + i * .95, .35) for i in range(2)]; X(gasp(.4), S['s24'] + .9, .10)
# ---------------------------------------------------------------- the mirror
z = S['s25']; A(buzz(E_['s26'] - z) * env(int((E_['s26'] - z) * SR), .02, .3), z, .035); X(click(), z + .02, 1.); X(knock(.05), z + .02, .3)
def drip(): t = tt(.12); return (np.sin(2 * np.pi * np.cumsum(900 + 1300 * t / .12) / SR) * np.exp(-t * 38)).astype(np.float32)
[X(verb(drip(), .8, .5), z + .5 + i * 1.23, .16, .3) for i in range(5)]; z = S['s26']; [(X(knock(.05), z + .45 + .13 * i, .40), X(click(), z + .45 + .13 * i, .5)) for i in range(10) if i != 3]; X(impact(1.1, 70, 28), z + .45 + 1.3, .55)
# ---------------------------------------------------------------- everything
z = S['s26r']; zz = E_['s26r']; rn = int((zz - z) * SR); tp = np.arange(rn) / SR; rw = bf(noise(rn / SR), 'band', [700, 5200])[:rn] * (.35 + .65 * np.abs(np.sin(2 * np.pi * np.cumsum(9 + 26 * tp) / SR))) ; rw = rw + .35 * np.sin(2 * np.pi * np.cumsum(500 + 1900 * tp / tp[-1]) / SR); X((rw * np.linspace(.35, 1, rn)).astype(np.float32), z, .16); [(X(click(), z + (zz - z) * i / 10, .5), X(whoosh(.10), z + (zz - z) * i / 10, .16)) for i in range(10)]; X(impact(.5, 90, 40), zz, .35); X(shimmer(1.0), zz, .10)
for n in ('n1', 'n2', 'n3'): X(shimmer(.7), MK[n][0] - .10, .09, -.3); X(pop(300), MK[n][1] + .25, .18, -.2)
[X(step(.08, .9), S['fa'] + .15 + i * .35, .15, -.5 + .1 * i) for i in range(3)]; [X(step(.09, 1.), MK['n1'][1] - .2 + i * .35, .24, .2 + .15 * i) for i in range(4)]; [X(step(.09, 1.), MK['n2'][1] - .15 + i * .35, .24, .2 + .15 * i) for i in range(3)]; X(whoosh(.22), S['fb'] - .05, .28); X(whoosh(.22), S['fc'] - .05, .28); X(rustle(.3), S['fb'] + .1, .22, -.3); X(knock(.06), S['fc'] + .45, .15, -.3)
be = at('was everything') + .16 - .16 + 0.; z = S['ra']; X(revswell(max(.4, be - z)), z, .13); X(impact(1.2, 110, 38), be, .55); X(shimmer(1.8), be, .28); X(shimmer(1.6), be + .3, .18, .4); [X(bell(m2f(m), 1.8), be + .05 * i, .06) for i, m in enumerate((81, 88, 93))]
[X(heartbeat(), S['ra'] + .15 + i * .85, .28) for i in range(2)]; X(rustle(.25), S['s30'] + .9, .12)
X(gasp(.35), S['s31'] + .15, .08); z = S['s32']; [X(step(.09, 1.), z + .15 + k * .37, .22, -.4 + .1 * k) for k in range(5)]; X(whoosh(.45), TOTAL - .62, .40, .1)
# ================================================================ voices on top
def load(p):
    sr, x = wavfile.read(p); x = x.astype(np.float32); x = x / 32768 if np.abs(x).max() > 2 else x
    return x if x.ndim == 1 else x.mean(1)
v = np.zeros(NS, np.float32); x = load('voice.wav'); v[:min(NS, len(x))] += x[:NS]; v = bf(v, 'high', 75, 2); 
for nm in ('n1', 'n2', 'n3'): i, j = int((MK[nm][0] - .05) * SR), int((MK[nm][1] + .05) * SR); w = verb(v[i:j].copy(), .9, .22); n = min(len(w), NS - i); v[i:j] = 0; v[i:i + n] += w[:n]
e = np.abs(v); pk = np.maximum.reduceat(e, np.arange(0, NS, 48)); s_ = 0.; en = np.zeros(len(pk), np.float32); u48, d48 = np.exp(-1 / .008 / 1000), np.exp(-1 / .24 / 1000)
for i_, x_ in enumerate(pk): c_ = u48 if x_ > s_ else d48; s_ = c_ * s_ + (1 - c_) * x_; en[i_] = s_
envv = np.interp(np.arange(NS), np.arange(len(en)) * 48, en).astype(np.float32); ref = np.percentile(envv[envv > 1e-3], 60); envv = np.clip(envv / ref, 0, 1); vp = v / np.abs(v).max() * .9; act = envv > .4
def out(name, withmusic):
    BED = snd.sfx * (1 - .45 * envv)[:, None] * .62 + snd.amb * (1 - .35 * envv)[:, None] * .75 + (mus * (1 - .55 * envv)[:, None] * .80 if withmusic else 0); G_ = np.ones(NS, np.float32)
    for nm, a, b_ in SHL:
        i, j = int(a * SR), int(b_ * SR); w = act[i:j]
        if w.any(): r = 20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9)); t_ = 8. if nm in ('s20', 's21', 's22') else 9.5; G_[i:j] = 10 ** (min(0, r - t_) / 20)
    k_ = int(.06 * SR); G_ = np.convolve(np.pad(G_, k_, 'edge'), np.ones(2 * k_ + 1, np.float32) / (2 * k_ + 1), 'valid')[:NS]; BED = BED * (1 - (1 - G_) * np.clip(envv * 1.6, 0, 1))[:, None]
    mix = (BED + np.stack([vp, vp], 1))[:NL]; mix = np.tanh(mix * 1.05) / np.tanh(1.05); mix = mix / np.abs(mix).max() * .94; wavfile.write(name, SR, (mix * 32767).astype(np.int16)); print(name, end=': ')
    for nm, a, b_ in SHL:
        i, j = int(a * SR), int(b_ * SR); w = act[i:j]; q = 20 * np.log10(np.sqrt((BED[i:j] ** 2).mean()) + 1e-9)
        print(nm, ('%.1f' % (20 * np.log10(np.sqrt((vp[i:j][w] ** 2).mean()) / np.sqrt((BED[i:j][w] ** 2).mean() + 1e-9))) if w.any() else '-') + '/%.0f' % q, end='  ')
    print()
out('mix_nomusic.wav', False); out('mix.wav', True)
