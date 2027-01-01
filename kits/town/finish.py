"""joined.mp4 + master.wav -> <cfg.NAME>.mp4; over 92 MB (GitHub takes 100 at most) it is encoded again to fit"""
import subprocess, os
from cfg import NAME
o = NAME + '.mp4'; run = lambda *a: subprocess.run(['ffmpeg', '-y', '-v', 'error', *a], check=True)
run('-i', 'joined.mp4', '-i', 'master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', o); mb = os.path.getsize(o) / 1e6
if mb > float(os.environ.get('MAXMB', 92)):
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', o], capture_output=True, text=True).stdout); k = int((float(os.environ.get('MAXMB', 92)) - 4) * 8000 / d - 256)
    run('-i', o, '-c:v', 'libx264', '-preset', 'fast', '-b:v', f'{k}k', '-maxrate', f'{int(k * 2.2)}k', '-bufsize', f'{k * 3}k', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-movflags', '+faststart', 'small.mp4'); os.replace('small.mp4', o); print('encoded again at', k, 'kbit/s')
print(o, round(os.path.getsize(o) / 1e6, 1), 'MB')
