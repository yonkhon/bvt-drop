"""takes the frayed look out of cuffs, hems and collars: smooths only the rims of the garments in cloth*.npz (run once)"""
from base import *
import cloth as C, shutil
for k in ('', '_lo'):
    f = HERE + f'/cloth{k}.npz'; os.path.exists(f + '.raw') or shutil.copy(f, f + '.raw'); z = dict(np.load(f + '.raw'))
    for g in ('sw', 'pa'):
        V, F, R = z[g + '_v'].astype(float), z[g + '_f'], z[g + '_r']; H1 = np.c_[R, np.ones(len(R))]
        if g == 'sw': t = np.max([-(H1 @ np.linalg.inv(C.armM(sg)).T)[:, 2] * (R[:, 0] * -sg > .45) for sg in (1, -1)], 0); m = np.maximum.reduce([sst(t, .47, .56), sst(R[:, 2], .80, .72) * (t < .1), sst(R[:, 2], 1.42, 1.47) * (np.abs(R[:, 0]) < .25)])
        else: m = np.maximum(sst(R[:, 2], .16, .08), sst(R[:, 2], .68, .74))
        E = np.concatenate([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 3]], F[:, [3, 0]]]); E = E[E[:, 0] != E[:, 1]]; E = np.unique(np.sort(E, 1), axis=0); n = np.zeros(len(V)); np.add.at(n, E[:, 0], 1); np.add.at(n, E[:, 1], 1); n = np.maximum(n, 1)[:, None]
        for i in range(26 if not k else 6):
            for a in (.55, -.50): S_ = np.zeros_like(V); np.add.at(S_, E[:, 0], V[E[:, 1]]); np.add.at(S_, E[:, 1], V[E[:, 0]]); V = V + a * m[:, None] * (S_ / n - V)
        z[g + '_v'] = V.astype(np.float32); print(k or 'full', g, round(float(m.mean()), 3))
    np.savez_compressed(f, **z)
