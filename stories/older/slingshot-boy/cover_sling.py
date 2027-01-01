import sys; sys.argv = ['x', 'none']; sys.path.insert(0, '.')
import film_sling, story, cv2
story.captions = lambda fr, T_: None
f0 = story.FN['s01']; story.FN['s01'] = lambda T_, u, d: {k: v for k, v in f0(T_, u, d).items() if k != 'title'}
e = story.engine()
for nm, u in (('s01', .03), ('s09', .75), ('s01', .14)):
    s = [x for x in story.SH if x['name'] == nm][0]; fr = story.frame(e, s, s['t0'] + u, 0); cv2.imwrite(f'bg_{nm}_{u:.2f}.jpg', cv2.cvtColor(fr, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
e.close()
