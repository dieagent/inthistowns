"""Render one isolated take per cue. Run from project root."""
import json, sys, subprocess, urllib.request
from pathlib import Path
slug=sys.argv[1] if len(sys.argv)>1 else 'blink'
mode=sys.argv[2] if len(sys.argv)>2 else 'kokoro'
lines=json.loads(Path(f'episodes/{slug}/lines.json').read_text())
out=Path('work')/slug
out.mkdir(parents=True,exist_ok=True)
def asset(file):
 p=Path('models')/file
 p.parent.mkdir(exist_ok=True)
 if not p.exists():
  url='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'+file
  urllib.request.urlretrieve(url,p.with_suffix('.part'))
  p.with_suffix('.part').replace(p)
 return str(p)
if mode=='kokoro':
 from kokoro_onnx import Kokoro
 import soundfile as sf
 model=Kokoro(asset('kokoro-v1.0.onnx'),asset('voices-v1.0.bin'))
for i,(start,end,v,line) in enumerate(lines):
 file=out/f'{i}.wav'
 if mode=='kokoro':
  samples,sr=model.create(line,voice=v,speed=1.03,lang='en-gb' if v.startswith('b') else 'en-us')
  sf.write(file,samples,sr)
 elif mode=='flite':
  voice={'am_michael':'rms','am_fenrir':'slt','bm_george':'awb'}[v]
  (out/'words.txt').write_text(line)
  subprocess.run(['ffmpeg','-loglevel','error','-y','-f','lavfi','-i',f'flite=textfile={out}/words.txt:voice={voice}','-ar','24000',file],check=True)
 else: raise ValueError(mode)
 print(file,line)
(out/'voice.txt').write_text(mode)
