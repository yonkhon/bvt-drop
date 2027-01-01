"""one recording with all lines of ONE other voice -> one clip per line + the SIDET / SIDEW blocks for cfg.py
python3 split.py dl/side.mp3 "h1=Sorry... do I know you?" "h2=Too slow!" ..   (in the order they are spoken)"""
import sys, json, subprocess, re
src = sys.argv[1]; L = [a.split('=', 1) for a in sys.argv[2:]]; open('dl/_side.txt', 'w').write(' '.join(re.sub(r'\\[.*?\\]', '', t) for _, t in L))
r = subprocess.run([sys.executable, 'psalign.py', src, 'dl/_side.txt', 'dl/_side.json'], capture_output=True, text=True); print(r.stdout[-300:], r.stderr[-300:]); W = json.load(open('dl/_side.json'))['words']; dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout); k = 0; T = {}; S = {}; pos = []
for nm, t in L: n = len(re.sub(r'\\[.*?\\]', '', t).split()); pos.append((nm, W[k:k + n])); k += n
for i, (nm, w) in enumerate(pos):
    a = max(0, w[0]['start'] - .12) if not i else max((pos[i - 1][1][-1]['end'] + w[0]['start']) / 2, w[0]['start'] - .15); b = min(dur, w[-1]['end'] + .25) if i == len(pos) - 1 else min((w[-1]['end'] + pos[i + 1][1][0]['start']) / 2, w[-1]['end'] + .25)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-q:a', '2', f'dl/{nm}.mp3'], check=True); T['@' + nm] = [q['text'] for q in w]; S['@' + nm] = [(round(q['start'] - a, 2), round(q['end'] - a, 2)) for q in w]
print('SIDET =', T); print('SIDEW =', S)
