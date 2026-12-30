"""Original foley and score, mono at 48 kHz. No loops sampled."""
import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
from pathlib import Path
import json,subprocess
out=Path('work/blink')
rate=48000
bed=np.zeros(rate*15)
voice=bed.copy()
rng=np.random.default_rng(82)
def time(d):return np.arange(round(rate*d))/rate
def put(t,s,track=bed):
 a=round(rate*t);n=min(len(track)-a,len(s))
 track[a:a+n]+=s[:n]*np.minimum(1,np.arange(n)[::-1]/280)
def air(t,d,g,f,up=False):
 x=time(d)
 y=sosfilt(butter(2,f,fs=rate,output='sos'),rng.normal(size=len(x)))
 put(t,y/np.std(y)*g*(np.sin(np.pi*x/d)**2 if up else np.exp(-x*9/d)))
def hit(t,g):
 x=time(.59)
 put(t,g*np.sin(6.283*(47*x+1.61*(1-np.exp(-78*x))))*np.exp(-9*x))
 air(t,.21,g*.23,2300)
def bell(t,f,g,d):
 x=time(d)
 put(t,g*(np.sin(x*f*6.283)+.23*np.sin(x*f*12.61)+.095*np.sin(x*f*24.87))*np.exp(-4*x/d)*np.minimum(1,x*220))
def growl(t,f,d):
 x=time(d)
 y=sum(np.sin(x*(f+b)*6.283+.25*np.sin(22*x)) for b in [-.65,.6,0])
 put(t,.064*np.tanh(y*1.8)*np.minimum(x*31,1)*np.exp(-2*x/d))
for t,g in [(0,.21),(.71,.13),(1.25,.15),(2.25,.41),(3.11,.21),(3.92,.14),(9.29,.26),(14,.179)]:hit(t,g)
for t,f,d in [(0,73.42,.68),(.71,110,.44),(1.25,65.4,.58),(2.26,55,.78),(3.13,58.27,.38),(3.51,55,.55),(14,73.42,.84)]:growl(t,f,d)
for t in [.34,1.02,1.72,2.61,3.45,14.4,14.84]:air(t,.21,.073,6200)
for t in [4.25,4.97,5.67,6.21,6.66,7.08,7.45,7.76,8.06,8.32,8.55]:
 air(t,.07,.035,4700);bell(t,1100,.053,.073)
for t in np.arange(6.66,8.7,.156):air(t,.09,.019,3500,True)
for t,d,g in [(1.69,.36,.042),(2.11,.26,.074),(8.61,.32,.036),(9.17,.37,.068),(13.72,.45,.053)]:air(t,d,g,1210,True)
for t,f in [(9.66,440),(9.91,554.37),(10.23,830.61),(10.27,220),(11.93,659.25),(12.44,554.37),(12.49,880),(12.52,329.63),(13.42,493.88)]:bell(t,f,.073,1.43)
for i,(start,end,v,text) in enumerate(json.loads(Path('episodes/blink/lines.json').read_text())):
 hz,y=wavfile.read(out/f'{i}.wav')
 y=y.astype(float)
 l=np.where(abs(y)>abs(y).max()*.012)[0]
 y=y[max(0,l[0]-480):l[-1]+960]
 ratio=.81 if i==5 else (1.105 if i in (4,6) else 1.)
 speed=max(len(y)/hz/(end-start)/ratio,.91 if i in [3,4,5,6] else 1.)
 data=subprocess.check_output(['ffmpeg','-v','error','-f','f32le','-ar',str(round(hz*ratio)),'-i','pipe:','-af',f'atempo={speed},highpass=f=73','-ar',str(rate),'-f','f32le','pipe:'],input=y.astype('f').tobytes())
 take=np.frombuffer(data,'f')
 take=.56*np.tanh(take/(3.4*np.std(take)))
 put(start,take,voice)
 if i==5:
  for dt in [.064,.152,.23]:put(start+dt,take*(.2-dt*.48),voice)
bed*=1-.38*np.minimum(1,np.convolve(np.abs(voice[::96]),np.ones(64),'same').repeat(96)*.34)
audio=np.tanh((bed+voice)*1.27)
audio[-960:]*=np.linspace(1,0,960)
wavfile.write(out/'mix.wav',rate,(audio*29000).astype('int16'))
