"""python3 cover.py "LINE ONE" "LINE TWO" [W SPP]  -> cover.jpg (1080x1920).  film.py needs `def cover():` that sets up one picture like a shot does and returns its post dict (leave the top 340 px free for the two lines)."""
import sys, subprocess, os, json
if sys.argv[1] != '--text':
    l1, l2 = sys.argv[1:3]; W_, spp = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1080, 24); sys.argv = ['film.py']
    import film, stage
    stage.SH.clear(); stage.SH.append(dict(name='cover', t0=0., t1=10., two=False, f=lambda T, u, d: film.cover())); stage.setup(W_, W_ * 16 // 9, spp); json.dump(stage.shoot(0., stage.HERE + '/cover_raw.png'), open('cover_raw.json', 'w')); sys.exit(subprocess.run([sys.executable, 'cover.py', '--text', l1, l2]).returncode)
import cv2, numpy as np, post
p = json.load(open('cover_raw.json')); p.update(f=100, title=0); im = cv2.imread('cover_raw.png'); im = cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_CUBIC) if im.shape[1] != 1080 else im; a = post.finish(im, p, 0, -5.).astype(np.float32)
for t, y, c in ((sys.argv[2], 165, (255, 255, 255)), (sys.argv[3], 285, (255, 214, 64))): post.blit(a, post.text(t, min(112, int(112 * 15 / max(15, len(t) * 1.05))), c, 15), 540, y)
cv2.imwrite('cover.jpg', np.clip(a, 0, 255).astype(np.uint8), [1, 92]); print('cover.jpg')
