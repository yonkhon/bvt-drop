"""python3 pack.py out.json [film]   -> this folder as one file (code, page, font, hair).  With `film` the starters (film.py cfg.py score.py voice.json) are taken from starters/, not from your film.  Unpack: see GUIDE"""
import sys, json, os, glob, base64, zlib
z = lambda f: ['z', base64.b64encode(zlib.compress(open(f, 'rb').read(), 9)).decode()]; ST = ('film.py', 'cfg.py', 'score.py', 'voice.json')
F = {f: ['t', open(f).read()] for f in sorted(glob.glob('*.py') + glob.glob('*.sh') + ['page.html', 'page.js', 'example_voice.json']) if f not in ST}
F.update({f: z(f) for f in sorted(glob.glob('hair_*.png') + glob.glob('*.otf') + ['page.bundle.js'])}); F.update({'starters/' + s: ['t', open('starters/' + s).read()] for s in ST}); F.update({s: ['t', open('starters/' + s).read()] for s in ST})
json.dump(dict(name='blockville-kit', files=F), open(sys.argv[1], 'w')); print(len(F), 'files', os.path.getsize(sys.argv[1]), 'bytes')
