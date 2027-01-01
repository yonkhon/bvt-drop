"""the channel's 2-second 'SUB FOR PART 2' outro (text only, music only), rendered in the default town set -> scenes_o/outro.mp4"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
from story import *
import story, robloxfit as RF, types
story.OUTRO_LEN = 2.0; story.OUTRO_VOICE[:] = []
_c0 = story.cine
def _cine(img, dep, cam, o): o['dof'] = 0.; o.setdefault('ao', .5); return _c0(img, dep, cam, o)
story.cine = _cine
src = story.outro_overlay
def ov(fr, u):
    for txt, sz, col, t0_, cy in (('SUB', 190, (255, 255, 255), .08, 320), ('FOR PART 2!', 142, (255, 214, 64), .28, 520)):
        if u < t0_: continue
        s_ = .45 + .55 * eob((u - t0_) / .22); s_ *= 1 + .02 * math.sin(u * 6 + cy); blit(fr, cv2.resize(story.outro_word(txt, sz, col), None, fx=s_, fy=s_, interpolation=cv2.INTER_LINEAR), 540, cy, clamp((u - t0_) / .06))
    if u > .6: blit(fr, story.outro_word('@BlockvilleTales.stories', 52, (255, 255, 255)), 540, 660, clamp((u - .6) / .15))
    fr2 = fr.copy(); src(fr2, u); fr[1150:] = fr2[1150:]
story.outro_overlay = ov
init(types.SimpleNamespace(key=lambda w: w, g=lambda t: t, N=[]))
@shot('outro', 0.)
def outro(T_, u, d): return story.outro_scene(T_, u, d)
finish(2.0)
run(sys.argv[1], sys.argv[2:])
