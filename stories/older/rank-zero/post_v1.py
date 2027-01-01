"""Post-production for the Blender film: join shots, burn captions + dialogue cards, build the score, mux.
python3 post.py <shots_dir> <out.mp4>
"""
import json, os, sys, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'b'))
FPS = 24; W, H = 1080, 1920; SR = 44100
TL = json.load(open(os.path.join(HERE, 'timeline.json')))
ORDER = ['S01', 'S02', 'S03', 'S04', 'S05', 'S06', 'S07', 'S08', 'S09', 'S10', 'S11', 'S12', 'K1', 'S13', 'S14', 'S15', 'S16', 'S17',
         'S18', 'S19', 'K2', 'S20', 'S21', 'S22', 'E1', 'S23', 'S24', 'S25', 'S26', 'S27', 'S28', 'S29', 'S30', 'S31', 'S32', 'S33']
BLACK = 1.0
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'

def shot_times():
    src = open(os.path.join(HERE, 'b', 'lumen.py')).read()
    import re
    out = {}
    for m in re.finditer(r"@shot\('(\w+)', ([\d.]+), ([\d.]+)\)", src): out[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    return out

def find_shot(d, name):
    for f in sorted(os.listdir(d)):
        if f.startswith(name + '_') and f.endswith('.mp4'): return os.path.join(d, f)

def join(shots_dir, out):
    st = shot_times(); parts = []
    for i, n in enumerate(ORDER):
        t0, t1 = st[n]; nf = round(t1 * FPS) - round(t0 * FPS)
        src = find_shot(shots_dir, n); p = f'/tmp/part_{i:02d}.mp4'
        if src:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', f'scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=2,trim=end_frame={nf},setpts=PTS-STARTPTS',
                            '-an', '-c:v', 'libx264', '-crf', '16', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', p], check=True)
        else:   # missing shot: a dark placeholder with its name
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=0x202028:s={W}x{H}:r={FPS}', '-frames:v', str(nf),
                            '-vf', f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='{n} missing':fontcolor=white:fontsize=80:x=(w-tw)/2:y=(h-th)/2",
                            '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', p], check=True)
        parts.append(p)
    p = '/tmp/part_black.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r={FPS}', '-frames:v', str(round(BLACK * FPS)),
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', p], check=True); parts.append(p)
    with open('/tmp/parts.txt', 'w') as f:
        for p in parts: f.write(f"file '{p}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/tmp/parts.txt', '-c', 'copy', out], check=True)

# ---------------------------------------------------------------- captions
def font(sz, wght=900):
    f = ImageFont.truetype(FONT, sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f

def caption_groups():
    """1-2 words per caption, never crossing a sentence end; hidden while a side voice speaks"""
    ws = TL['words']; groups = []; cur = []
    for w in ws:
        cur.append(w)
        end = w['text'][-1] in '.,?!…' or w['text'].endswith('...')
        if len(cur) == 2 or end or (len(cur) == 1 and len(w['text']) >= 9):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        t0 = g[0]['s']; t1 = groups[i + 1][0]['s'] if i + 1 < len(groups) else g[-1]['e'] + .4
        t1 = min(t1, g[-1]['e'] + .5)
        txt = ' '.join(x['text'] for x in g).upper().replace('...', '…')
        out.append((t0, t1, txt))
    return out

SIDE_TXT = {0: ('KADE', 'A ZERO? GO BACK TO THE DARK, RAT.'), 1: ('KADE', "LET'S SEE WHAT NOTHING CAN DO."), 2: ('EMMA', 'JAKE… YOUR EYES.')}
SIDE_COL = {'KADE': (255, 201, 60), 'EMMA': (255, 120, 90)}

def draw_outlined(d, xy, txt, f, fill, stroke=14, anchor='mm'):
    d.text(xy, txt, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0), anchor=anchor)

def pop(u):   # ease-out-back scale for 0..1 over the first frames
    if u >= 1: return 1.
    c1 = 1.9; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2

def overlay_frame(t, caps, sides):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    speaking = None
    for i, s in enumerate(sides):
        dur = s['b'] - s['a']
        if s['at'] - .05 <= t <= s['at'] + dur + .15: speaking = (i, t - s['at'])
    if speaking:
        who, txt = SIDE_TXT[speaking[0]]; u = min(1, speaking[1] / .2); sc = max(.05, pop(u))
        layer = Image.new('RGBA', (W, 560), (0, 0, 0, 0)); ld = ImageDraw.Draw(layer)
        words = txt.split(); lines = []; line = ''
        for w in words:
            if len(line + ' ' + w) > 16: lines.append(line.strip()); line = w
            else: line += ' ' + w
        lines.append(line.strip())
        bw = 920; bh = 120 + 105 * len(lines)
        ld.rounded_rectangle([(W - bw) / 2, 40, (W + bw) / 2, 40 + bh], 46, fill=(255, 255, 255, 245), outline=(0, 0, 0, 255), width=10)
        draw_outlined(ld, ((W - bw) / 2 + 70, 40), who, font(62), SIDE_COL[who], stroke=10, anchor='lm')
        for k, l in enumerate(lines):
            ld.text((W / 2, 40 + 110 + k * 105), l, font=font(80, 850), fill=(20, 20, 24), anchor='mm')
        if sc != 1: layer = layer.resize((int(W * sc), int(560 * sc)), Image.LANCZOS)
        im.alpha_composite(layer, (int((W - layer.width) / 2), int(1230 + (560 - layer.height) / 2)))
        return im
    for t0, t1, txt in caps:
        if t0 <= t < t1:
            u = min(1, (t - t0) / .12); sc = max(.05, pop(u))
            f = font(int(132 * sc)); y = 1380
            draw_outlined(d, (W / 2, y), txt, f, (255, 224, 58), stroke=int(16 * sc))
            break
    return im

def burn(src, out):
    caps = caption_groups(); sides = TL['side']
    probe = subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', src], capture_output=True, text=True)
    nf = int(probe.stdout.strip())
    dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                            '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(nf):
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3: break
        t = i / FPS
        fr = Image.frombytes('RGB', (W, H), raw).convert('RGBA')
        ov = overlay_frame(t, caps, sides)
        if t < 2.6:   # title card pops in at 0.25 s
            u = min(1, max(0, (t - .25) / .2)); sc = pop(u) if t > .25 else 0
            if sc > .02:
                d = ImageDraw.Draw(ov); draw_outlined(d, (W / 2, 300), 'THE RANK ZERO', font(int(100 * sc)), (255, 255, 255), stroke=int(14 * sc))
        fr.alpha_composite(ov); enc.stdin.write(fr.convert('RGB').tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()

# ---------------------------------------------------------------- score
def env(n, a=.01, r=.3):
    e = np.ones(n); na = min(n, max(1, int(a * SR))); nr = min(n, max(1, int(r * SR)))
    e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return e

def tone(f, dur, kind='sine', amp=1., a=.01, r=.3, detune=0):
    t = np.arange(int(dur * SR)) / SR; out = np.zeros_like(t)
    for dv in ([0] if not detune else [-detune, 0, detune]):
        ff = f * (1 + dv)
        if kind == 'sine': out += np.sin(2 * np.pi * ff * t)
        elif kind == 'saw': out += 2 * ((t * ff) % 1) - 1
        elif kind == 'tri': out += 2 * np.abs(2 * ((t * ff) % 1) - 1) - 1
    return out / (1 if not detune else 3) * env(len(t), a, r) * amp

def lowpass(x, cutoff):
    a = math.exp(-2 * math.pi * cutoff / SR); y = np.zeros_like(x); prev = 0.
    # vectorised one-pole via lfilter-like loop in chunks
    from scipy.signal import lfilter
    return lfilter([1 - a], [1, -a], x)

def kick(amp=1.):
    t = np.arange(int(.45 * SR)) / SR; f = 50 + 120 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) * amp

def noise_hit(dur, amp, cutoff=3000, decay=6.):
    t = np.arange(int(dur * SR)) / SR; n = np.random.RandomState(1).randn(len(t))
    return lowpass(n, cutoff) * np.exp(-t * decay) * amp

def boom(amp=1.):
    t = np.arange(int(3. * SR)) / SR; f = 35 + 60 * np.exp(-t * 3)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 1.5)
    return (s + noise_hit(3., .6, 900, 2.)) * amp

def riser(dur, amp=.4):
    t = np.arange(int(dur * SR)) / SR; f = 200 + 1800 * (t / dur) ** 2
    n = np.random.RandomState(2).randn(len(t))
    return (lowpass(n, 2500) * (t / dur) ** 2 * .7 + np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / dur) ** 3 * .3) * amp

def whoosh(amp=.25):
    t = np.arange(int(.5 * SR)) / SR; n = np.random.RandomState(3).randn(len(t))
    return lowpass(n, 1800) * np.sin(np.pi * t / .5) ** 2 * amp

def add(buf, x, t):
    i = int(t * SR)
    if i >= len(buf): return
    j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]

NOTE = lambda n: 440 * 2 ** ((n - 69) / 12)
def chord_pad(buf, t0, t1, notes, amp=.06, kind='saw', cutoff=1400):
    x = sum(tone(NOTE(n), t1 - t0, kind, 1, a=1.2, r=1.2, detune=.004) for n in notes)
    add(buf, lowpass(x, cutoff) * amp, t0)

def score(total, cuts, events):
    buf = np.zeros(int((total + 1) * SR))
    # A: wonder (0-31.5) — D minor/Bb/F/C pads + bell arps
    prog = [(38, 41, 45, 50), (34, 38, 41, 46), (41, 45, 48, 53), (36, 40, 43, 48)]
    t = 0.; k = 0
    while t < 31.5:
        chord_pad(buf, t, min(t + 4.2, 31.5), prog[k % 4], .05); k += 1
        for j, n in enumerate([74, 77, 81, 77, 74, 72, 74, 81]):
            add(buf, tone(NOTE(n), .5, 'sine', .05, a=.002, r=.45), t + j * .5)
        t += 4
    # B: humiliation (31.5-41.4) sad thin piano
    for j, n in enumerate([62, 65, 64, 60, 62, 57, 58, 57, 55, 57]):
        add(buf, tone(NOTE(n), 1.6, 'tri', .07, a=.005, r=1.4), 31.6 + j * 1.0)
    chord_pad(buf, 31.5, 41.4, (38, 45, 50), .03, 'sine')
    # C: night mystery (41.4-59.1) drone, ticks, heartbeat
    add(buf, lowpass(tone(NOTE(38), 17.7, 'saw', 1, a=2, r=2, detune=.003), 500) * .06, 41.4)
    for tt in np.arange(44.8, 59.1, .9):
        add(buf, kick(.35), tt); add(buf, kick(.22), tt + .25)
    for tt in np.arange(41.4, 59.1, .5): add(buf, tone(2400, .03, 'sine', .02, a=.001, r=.02), tt)
    # D: trial (59.1-85.4) drums + brass pads + risers
    trial = [(38, 45, 50, 53), (34, 41, 46, 50), (36, 43, 48, 52), (33, 40, 45, 49)]
    t = 59.1; k = 0
    while t < 85.4:
        chord_pad(buf, t, min(t + 2.2, 85.4), trial[k % 4], .06, cutoff=1800 + 400 * min(1, (t - 59) / 20)); k += 1; t += 2
    for tt in np.arange(59.1, 85.4, .5):
        add(buf, kick(.55 if (tt - 59.1) % 1 < .1 else .3), tt)
        if tt > 70: add(buf, noise_hit(.2, .12, 5000, 18), tt + .25)
    add(buf, riser(3.0, .35), 82.0)
    # E: the explosion and the rise (85.4-111) — big major pads
    hero = [(50, 54, 57, 62), (47, 50, 54, 59), (43, 47, 50, 55), (45, 49, 52, 57)]
    t = 87.0; k = 0
    while t < 104.9:
        chord_pad(buf, t, min(t + 2.6, 104.9), hero[k % 4], .05 if t < 94.5 else .035, cutoff=1600); k += 1; t += 2.4
    chord_pad(buf, 104.9, 111.0, (38, 50, 54, 57, 62, 66), .07, cutoff=2400)   # hero shot swell
    for tt in np.arange(104.9, 111, 1.0): add(buf, kick(.5), tt)
    # F: descent (111-125.2) dark drone + heartbeat speeding up + riser
    add(buf, lowpass(tone(NOTE(29), 14.2, 'saw', 1, a=3, r=.2, detune=.005), 300) * .12, 111.0)
    tt = 115.0; gap = 1.0
    while tt < 124.5:
        add(buf, kick(.5), tt); add(buf, kick(.3), tt + .22); tt += gap; gap = max(.35, gap * .9)
    add(buf, riser(4.0, .4), 121.2)
    # sfx
    for c in cuts: add(buf, whoosh(.12), max(0, c - .2))
    for kind, at in events:
        if kind == 'boom': add(buf, boom(.9), at)
        elif kind == 'hit': add(buf, boom(.5)[: int(1.2 * SR)], at)
        elif kind == 'zap': add(buf, noise_hit(.4, .35, 6000, 10), at); add(buf, tone(1200, .3, 'saw', .08, r=.25), at)
        elif kind == 'pop': add(buf, tone(880, .12, 'sine', .15, a=.002, r=.1), at)
    buf[int(125.2 * SR):] = 0  # silence on the cut to black
    add(buf, boom(.8), 125.22)
    return buf

def voice_track(total):
    def load(p):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True)
        return np.frombuffer(r.stdout, dtype=np.float32).copy()
    nar = load(os.path.join(HERE, 'nar.mp3')); kade = load(os.path.join(HERE, 'kade.mp3')); emma = load(os.path.join(HERE, 'emma.mp3'))
    out = np.zeros(int((total + 1) * SR))
    ins = [(34.2, kade, 0.0, 3.15), (64.12, kade, 3.7, 6.15), (75.5, emma, 0.2, 2.6)]
    cur = 0.; shift = 0.
    for at, src, a, b in ins:   # copy narration up to the insert point, then the side clip
        seg = nar[int(cur * SR): int(at * SR)]; add(out, seg, cur + shift)
        add(out, src[int(a * SR): int(b * SR)] * 1.0, at + shift + .1)
        shift += (b - a) + .25; cur = at
    add(out, nar[int(cur * SR):], cur + shift)
    return out

def mux(video, out, outro=None):
    st = shot_times(); total = st['S33'][1] + BLACK
    cuts = [st[n][0] for n in ORDER[1:]]
    events = [('pop', 31.6), ('hit', 29.9), ('zap', 70.3), ('zap', 71.6), ('zap', 72.9), ('zap', 73.9), ('hit', 78.6), ('boom', 86.8),
              ('pop', 90.5), ('pop', 91.0), ('hit', 93.2), ('pop', 54.4 + 2.0), ('hit', 51.5), ('hit', 84.1), ('hit', 104.9)]
    music = score(total, cuts, events); vox = voice_track(total)
    n = min(len(music), len(vox)); mix = vox[:n] * 1.0 + music[:n] * .55
    # duck music under voice
    venv = np.convolve(np.abs(vox[:n]), np.ones(2048) / 2048, mode='same')
    mix = vox[:n] + music[:n] * .55 * (1 - np.clip(venv * 6, 0, .55))
    mix = mix / max(1e-6, np.abs(mix).max()) * .92
    wav = '/tmp/mix.wav'
    import wave
    with wave.open(wav, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
    main = '/tmp/main_av.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', video, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', main], check=True)
    if outro and os.path.exists(outro):
        o2 = '/tmp/outro_n.mp4'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', outro, '-vf', f'scale={W}:{H},fps={FPS},format=yuv420p', '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast',
                        '-c:a', 'aac', '-ar', '44100', '-ac', '1', '-b:a', '192k', o2], check=True)
        with open('/tmp/fin.txt', 'w') as f: f.write(f"file '{main}'\nfile '{o2}'\n")
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '/tmp/fin.txt', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                        '-c:a', 'aac', '-b:a', '192k', out], check=True)
    else:
        os.replace(main, out)

if __name__ == '__main__':
    shots, out = sys.argv[1], sys.argv[2]
    if not os.environ.get('REUSE'):
        join(shots, '/tmp/joined.mp4'); burn('/tmp/joined.mp4', '/tmp/captioned.mp4')
    mux('/tmp/captioned.mp4', out, os.environ.get('OUTRO', '/mnt/user-data/uploads/5ee620f9-Subscribe_outro.mp4'))
    print('POSTDONE', out)
