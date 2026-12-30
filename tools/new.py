"""Start an episode from the pilot without sharing its publication or recordings."""
import sys,re
from pathlib import Path
slug=sys.argv[1]
if not re.fullmatch('[a-z][a-z0-9_-]*',slug):raise ValueError('Use a lowercase slug')
base=Path('episodes')/slug
base.mkdir()
for name in ['DIRECTION.md','lines.json','captions.json','scene.cpp','sound.py','spec.json']:
 s=(Path('episodes/blink')/name).read_text()
 if name=='sound.py':s=s.replace('episodes/blink/',f'episodes/{slug}/').replace('work/blink',f'work/{slug}')
 (base/name).write_text(s)
print('Replace the pilot plan and cues, then direct the new animation in',base)
