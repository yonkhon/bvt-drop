"""python3 captions.py out.mp4 part1.mp4 [part2.mp4 ..]   or   python3 captions.py out.mp4 'folder/*.jpg' fps : one-word captions + a light grade -> silent video"""
import sys, glob, subprocess, numpy as np, cv2, post as PO, words as WD
out, src = sys.argv[1], sys.argv[2:]; N = int(round(WD.TOTAL * 30))
def frames():
    if '*' in src[0]:
        f = sorted(glob.glob(src[0])); st = int(src[1]); im = {int(q[-9:-4]): q for q in f}; last = None
        for i in range(N): q = im.get(i); last = cv2.resize(cv2.imread(q), (1080, 1920), interpolation=cv2.INTER_CUBIC) if q else last; yield last
    else:
        for p in src:
            c = cv2.VideoCapture(p)
            while True:
                ok, f = c.read()
                if not ok: break
                yield f
crf = '17' if '*' not in src[0] else '24'; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast' if crf == '17' else 'veryfast', '-crf', crf, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out], stdin=subprocess.PIPE); k = 0
for f in frames():
    if k >= N: break
    p.stdin.write(PO.finish(f, k / 30, dict(u=1.)).tobytes()); k += 1
p.stdin.close(); assert p.wait() == 0; print(out, k, 'of', N)
