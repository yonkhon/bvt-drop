"""python3 strip.py out.jpg columns width frame,frame,..  -> finished pictures (with captions) side by side; frames = film time x 30.  `python3 strip.py out.jpg 9 200 every 45` takes one every 45 frames"""
import sys, cv2, json, numpy as np, post, words as WD
o, k, w = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); N = int(round(WD.TOTAL * 30)); F = list(range(0, N, int(sys.argv[5]))) if sys.argv[4] == 'every' else [int(x) for x in sys.argv[4].split(',')]; im = []
for f in F: im.append(cv2.resize(post.finish(cv2.imread(f'fr/{f:05d}.jpg'), f / 30, json.load(open(f'fr/{f:05d}.json'))), (w, w * 16 // 9), interpolation=cv2.INTER_AREA)); cv2.putText(im[-1], '%.1f' % (f / 30), (4, 16), 0, .5, (255, 255, 255), 1)
im += [np.zeros_like(im[0])] * (-len(im) % k); cv2.imwrite(o, np.vstack([np.hstack(im[i:i + k]) for i in range(0, len(im), k)]), [1, 88])
