"""Generate the reading edition or address individual zero-based reference frames."""
from pathlib import Path
import csv,sys,json
root=Path(__file__).resolve().parents[1]/'analysis'
style='Vertical 9:16 cinematic block-character 3D. Use beveled toy joints, sculpted hair, knitted cloth, restrained decal-like faces and physical contact shadows. Keep subject readable behind serif captions. '
details={
'43':'Blue-hour fantasy lane. Brown swept hair, green knit, red scarf, straw and pocketed hands against violet giants with fiery orbit rings. White cap marks the baker.',
'44':'Midnight tribunal. King in red, gold crown and broad beard, black helmets with gold piping, green sweater hero and white-apron baker. Maintain the axis between king and pair.',
'45':'Sunset field. Track a tiny white projectile, purple plumes, dark gold-edged plate, smiling officer, wooden shield with palm crest and relaxed green-clad thrower. Preserve outbound and returning vectors.',
'46':'Snow valley. Keep the lead in green with oversized pockets and red scarf, the white-bearded king in ice plate, troops in converging rows. Preserve the mountain centerline.',
'48':'Execution field at sunset. Gold cannon, navy general with curled white moustache and red feather, red guards in tall black hats, green-clad prisoner. Let the light follow the departing sun.'}
def shots(id):
 fps=30 if id in ['43','44'] else 24
 rows=list(csv.DictReader((root/(id+'.csv')).open()))
 beats=[x.split('|') for x in (root/'shots'/(id+'.txt')).read_text().splitlines()]
 for i,(n,cam,act,env,cut) in enumerate(beats):
  n=int(n);stop=int(beats[i+1][0]) if i+1<len(beats) else len(rows)
  assert n<stop and (i or n==0)
  p=f'{cam}. {act}. Light and set — {env}. Edit and sound — {cut}.'
  yield {'clip':id,'shot':i+1,'first':n,'last':stop-1,'fps':fps,'time':f'{n/fps:.3f}–{stop/fps:.3f}','direction':p},rows[n:stop]
def frames(id):
 for shot,rows in shots(id):
  for row in rows:
   n=int(row['frame']); length=len(rows)
   u=(n-shot['first'])/max(1,length-1)
   phase='Establish the entry pose' if u<.13 else 'Resolve toward the cut' if u>.85 else 'Continue the action'
   p=f"{style}{details[id]} {shot['direction']} {phase} at {u:.1%} of the beat. Match previous geometry. Target mean luma {row['luma']} / 255 and RGB change {row['delta_rgb']} / 255 relative to the preceding frame."
   yield {**shot,**row,'prompt':p}
if __name__=='__main__':
 if len(sys.argv)==1:
  for id in details:
   with (root/(id+'.md')).open('w') as f:
    print(f'# Reference 10000910{id}\n\n{style}{details[id]}\n\nApply this direction to every prompt. Inclusive frame ranges, exclusive time ends.\n',file=f)
    for s,_ in shots(id):print(f"### {s['shot']:02} · {s['time']} s · frames {s['first']}–{s['last']}\n\n{s['direction']}\n",file=f)
 else:
  id,n=sys.argv[1:3];found=False
  for k in (details if id=='all' else [id]):
   for r in frames(k):
    if n=='all' or int(r['frame'])==int(n):
     print(json.dumps(r,ensure_ascii=False));found=True
  if not found:raise SystemExit('No frame at that index')
