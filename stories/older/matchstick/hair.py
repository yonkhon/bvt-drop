"""hair_*.npz for scene.py out of the engine's hair cache: python3 hair.py path/to/bve/engine/hair_cache"""
import sys, numpy as np
for h in ('classic', 'short', 'pony', 'bun', 'beanie', 'long2', 'messy'): z = np.load(f'{sys.argv[1]}/{h}.npz'); np.savez_compressed(f'hair_{h}.npz', v=z['V'][:, :3], f=z['I'])
