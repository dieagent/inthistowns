"""Rebuild per-frame diagnostics from local originals."""
import numpy as np, subprocess as sp, sys, csv
from pathlib import Path
out=Path('analysis')
out.mkdir(exist_ok=True)
def decode(path,*args):
 return sp.check_output(['ffmpeg','-loglevel','error','-i',str(path),*args,'pipe:1'])
def scan(path):
 id=path.stem[-2:]
 fps=int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=r_frame_rate','-of','csv=p=0',str(path)]).split(b'/')[0])
 a=np.frombuffer(decode(path,'-vf','scale=108:192','-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo'),np.uint8).reshape(-1,192,108,3)
 audio=np.frombuffer(decode(path,'-ac','1','-ar','24000','-f','f32le'),np.float32)
 n=len(a); rms=np.sqrt((audio[:n*(24000//fps)].reshape(n,-1)**2).mean(1))
 data=[]; prev=None
 for i,rgb in enumerate(a):
  x=rgb.reshape(48,4,27,4,3).mean((1,3))
  y=x@np.array([.2126,.7152,.0722])
  hist=np.bincount((x//32).astype(int).reshape(-1,3)@[64,8,1],minlength=512)/y.size
  if prev is None: prev=x; old=hist
  diff=abs(x-prev).mean(); hdiff=abs(hist-old).sum()/2
  data.append([i,round(i/fps,4),round(y.mean(),1),round(diff,2),round(hdiff,3),round(20*np.log10(rms[i]+1e-7),1)])
  prev=x; old=hist
 with open(out/(id+'.csv'),'w') as f:
  w=csv.writer(f,lineterminator='\n'); w.writerow('frame,time_s,luma,delta_rgb,palette_distance,rms_dbfs'.split(',')); w.writerows(data)
 print(id,n, fps, [d[0] for d in data if d[3]>26 and d[4]>.22],flush=True)
if __name__=='__main__':
 for f in sorted(Path(sys.argv[1]).glob('10000910*.mp4')): scan(f)
