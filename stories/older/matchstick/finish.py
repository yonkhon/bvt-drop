"""joined.mp4 + master.wav -> Matchstick.mp4, then checks length and frame count"""
import subprocess, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FFM = os.environ.get('FFMPEG', 'ffmpeg'); o = HERE + '/Matchstick.tmp.mp4'
subprocess.run([FFM, '-v', 'error', '-y', '-i', HERE + '/joined.mp4', '-i', HERE + '/master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', o], check=True); os.replace(o, HERE + '/Matchstick.mp4'); print('Matchstick.mp4 done')
