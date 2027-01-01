"""python3 pack.py out.json  -> the whole kit in one file (every .py, .sh, the font and the hair meshes of this folder).  Unpack: python3 pack.py -x in.json folder"""
import sys, json, os, glob, base64, zlib
if sys.argv[1] == '-x':
    d = json.load(open(sys.argv[2]))['files']; os.makedirs(sys.argv[3], exist_ok=True); [open(os.path.join(sys.argv[3], k), 'wb').write(zlib.decompress(base64.b64decode(v[1])) if v[0] == 'z' else v[1].encode()) for k, v in d.items()]; print(len(d), 'files')
else:
    skip = {'film.py', 'cfg.py', 'score.py'} if len(sys.argv) > 2 and sys.argv[2] == 'keep-starters' else set(); old = json.load(open(sys.argv[3]))['files'] if skip else {}      # after a film: pack.py out.json keep-starters old_kit.json
    F = {f: ['t', open(f).read()] for f in sorted(glob.glob('*.py') + glob.glob('*.sh')) if f not in skip}; F.update({f: ['z', base64.b64encode(zlib.compress(open(f, 'rb').read(), 9)).decode()] for f in sorted(glob.glob('hair_*.png') + glob.glob('*.otf'))}); F.update({k: old[k] for k in skip})
    json.dump(dict(name='blockville-kit', files=F), open(sys.argv[1], 'w')); print(len(F), 'files', os.path.getsize(sys.argv[1]), 'bytes')
