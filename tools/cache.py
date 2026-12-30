"""Archive only the isolated takes for the current episode."""
import sys,json,zipfile,re
from pathlib import Path
slug=sys.argv[1]
if not re.fullmatch('[a-z][a-z0-9_-]*',slug):raise ValueError('Use a lowercase slug')
out=Path('episodes')/slug
folder=Path('work')/slug
files=[folder/f'{i}.wav' for i in range(len(json.loads((out/'lines.json').read_text())))]+[folder/'voice.txt']
if not all(f.exists() for f in files):raise SystemExit('Missing takes')
tmp=out/'takes.tmp'
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
 for f in files:z.write(f,f.name)
tmp.replace(out/'takes.zip')
