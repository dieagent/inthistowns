"""Fail on incomplete frame coverage, invalid audio cues or an unusable master."""
import json,subprocess as sp,sys
from pathlib import Path
from prompts import frames
import numpy as np
slug=sys.argv[1] if len(sys.argv)>1 else 'blink'
base=Path('episodes')/slug
for key,count in zip(('43','44','45','46','48'),(1203,1113,1457,1474,1645)):
 assert [int(f['frame']) for f in frames(key)]==list(range(count))
spec=json.loads((base/'spec.json').read_text())
secs=spec['frames']/spec['fps']
assert 15<=secs<=20
for name in ['lines','captions']:
 end=0
 for a,b,*_ in json.loads((base/(name+'.json')).read_text()):
  assert end<=a<b<=secs
  end=b
file=Path('examples')/(slug+'.mp4')
v,a=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',file]))['streams']
assert (v['codec_name'],a['codec_name'])==('h264','aac')
assert int(v['nb_frames'])==spec['frames'] and abs(float(v['duration'])-secs)<.01
assert (v['width'],v['height'])==(1080,1920) and abs(float(a['duration'])-secs)<.05
audio=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',file,'-map','0:a','-ac','1','-f','f32le','pipe:']),np.float32)
peak=20*np.log10(max(abs(audio)))
assert -12<peak<0
print(f"Passed 6892 reference frames, {secs}s portrait master, {spec['frames']} frames, decoded peak {peak:.1f} dBFS")
