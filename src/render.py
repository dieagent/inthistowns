"""Compile a shot program, composite the text and glow, encode a phone master."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import math,json,subprocess as sp,sys,os
from pathlib import Path
slug=sys.argv[1] if len(sys.argv)>1 else 'blink'
base=Path('episodes')/slug
out=Path('work')/slug
out.mkdir(parents=True,exist_ok=True)
captions=json.loads((base/'captions.json').read_text())
spec=json.loads((base/'spec.json').read_text())
w=int(os.getenv('WIDTH','1080'))
assert w%18==0
h=w*16//9
fontfile=os.getenv('FONT','/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf')
def composite(im,t):
 # Soft halation around highlights. Threshold before blur keeps facial shadows intact.
 small=im.resize((180,320),Image.Resampling.BILINEAR)
 shine=small.point([max(0,int((n-179)*.95)) for n in range(256)]*3).filter(ImageFilter.GaussianBlur(5))
 im=ImageChops.screen(im,shine.resize((w,h),Image.Resampling.BILINEAR))
 for start,end,text,accent in captions:
  if start<=t<end:
   u=min(1,(t-start)*6)
   scale=1+.081*math.sin(3.14*u)
   size=int(w*.089)
   FONT=ImageFont.truetype(fontfile,size)
   FONT=ImageFont.truetype(fontfile,int(size*min(1,.836*w/FONT.getlength(text))*scale))
   pen=ImageDraw.Draw(im)
   y=int(h*(.719+.014*(1-u)**3))
   if slug=='blink' and (t<1.25 or 2.25<=t<4.1 or 10.5<=t<15):y=int(h*.79)
   for d,c in [(w*.006,'#321e33'),(0,'#ffd968' if accent else '#fff9e8')]:
    pen.text((w*.485,y+d),text,font=FONT,fill=c,anchor='mm',stroke_width=max(1,int(w*.0054)),stroke_fill='#221326')
 return im
sp.run(['g++','-std=c++17','-O3','-fopenmp',base/'scene.cpp','-o',out/'scene'],check=True)
sp.run([sys.executable,base/'sound.py'],check=True)
fps=spec['fps']
dest=Path('examples')/f'{slug}.mp4'
dest.parent.mkdir(exist_ok=True)
with sp.Popen([out/'scene',str(w)],stdout=sp.PIPE) as frames,sp.Popen([
 'ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','pipe:',
 '-i',out/'mix.wav','-c:v','libx264','-threads','4','-crf','19','-preset','fast','-pix_fmt','yuv420p',
 '-c:a','aac','-b:a','160k','-movflags','+faststart',dest],stdin=sp.PIPE) as enc:
 for i in range(spec['frames']):
  im=Image.frombytes('RGB',(w,h),frames.stdout.read(3*w*h))
  enc.stdin.write(composite(im,i/fps).tobytes())
  if i%48==0:print('frame',i,flush=True)
 enc.stdin.close()
 assert enc.wait()==frames.wait()==0
