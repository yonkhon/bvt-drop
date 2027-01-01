"""python3 cover.py "LINE ONE" "LINE TWO" -> cover.jpg (1080x1920).  film.py needs `def cover(): sky(..); ..; return things, camera` (leave the top 420 px free for the two lines)"""
import sys, subprocess, cv2, numpy as np, post
subprocess.run([sys.executable, 'film.py', 'cover', 'cover_raw.png'], check=True); a = cv2.imread('cover_raw.png').astype(np.float32); g = a.mean(2, keepdims=True); a = np.clip(g + (a - g) * 1.12, 0, 255) * post.VG
for i, t in enumerate(sys.argv[1:3]): post.blit(a, post.text(t, min(140, int(140 * 12 / max(12, len(t)))), (255, 255, 255) if i == 0 else (255, 214, 64), 18), 540, 190 + 150 * i)
cv2.imwrite('cover.jpg', np.clip(a, 0, 255).astype(np.uint8), [1, 93]); print('cover.jpg')
