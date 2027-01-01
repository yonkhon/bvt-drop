"""joined.mp4 + master.wav -> <cfg.NAME>.mp4"""
import subprocess, os, sys
from cfg import NAME
HERE = os.path.dirname(os.path.abspath(__file__)); FFM = os.environ.get('FFMPEG', 'ffmpeg'); o = f'{HERE}/{NAME}.tmp.mp4'
subprocess.run([FFM, '-v', 'error', '-y', '-i', HERE + '/joined.mp4', '-i', HERE + '/master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', o], check=True); os.replace(o, f'{HERE}/{NAME}.mp4'); print(NAME + '.mp4 done')
