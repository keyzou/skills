#!/usr/bin/env python3
"""Cut every still stretch of a screen video down to a short hold,
except stills that show a proof frame (magenta #ff00ff, see proof.js), held up to proof_s.
Output: H.264 MP4, 1280x800 (scaled and padded), 30 fps, ready to join.
usage: tighten.py in out.mp4 [hold_s=1.8] [min_freeze_s=1.5] [proof_s=5]"""
import re, subprocess, sys
src, dst = sys.argv[1], sys.argv[2]
hold = float(sys.argv[3]) if len(sys.argv) > 3 else 1.8
minf = float(sys.argv[4]) if len(sys.argv) > 4 else 1.5
proof = float(sys.argv[5]) if len(sys.argv) > 5 else 5.0
dur = float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src]))
log = subprocess.run(['ffmpeg','-hide_banner','-i',src,'-vf',f'freezedetect=n=0.002:d={minf}','-map','0:v','-f','null','-'],capture_output=True, text=True).stderr
starts = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', log)]
ends = [float(x) for x in re.findall(r'freeze_end: ([\d.]+)', log)]
ends += [dur] * (len(starts) - len(ends))

def framed(t):
    w, h = 160, 100
    raw = subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{t:.3f}','-i',src,'-frames:v','1','-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n = sum(1 for i in range(0, len(raw) - 2, 3) if raw[i] > 200 and raw[i+1] < 80 and raw[i+2] > 200)
    return n > 40

cuts = []
for s, e in zip(starts, ends):
    keep_for = proof if framed((s + e) / 2) else hold
    if e >= dur - 0.1: keep_for = max(keep_for, 3.0)  # closing shot
    cuts.append((s + keep_for, e))
cuts = [(a, b) for a, b in cuts if b > a]
keep, t = [], 0.0
for a, b in cuts:
    if a > t: keep.append((t, a))
    t = b
if t < dur: keep.append((t, dur))
expr = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in keep)
vf = f"fps=30,select='{expr}',setpts=N/FRAME_RATE/TB,scale=1280:800:force_original_aspect_ratio=decrease,pad=1280:800:(ow-iw)/2:(oh-ih)/2:color=0x0b1118"
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',src,'-vf',vf,'-an','-c:v','libx264','-pix_fmt','yuv420p','-movflags','+faststart',dst], check=True)
print(f'{src}: {dur:.1f}s -> kept {sum(b-a for a,b in keep):.1f}s')
