#!/usr/bin/env python3
"""Independent design reference; no DB, browser or production RNG keys."""
import argparse, hashlib, hmac, json, math, re, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent

def load(name):return json.loads((ROOT/'docs/catalogs'/name).read_text(encoding='utf-8'))
def luminance(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 return sum(w*(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for w,x in zip((.2126,.7152,.0722),rgb))
def ratio(a,b):
 x,y=sorted((luminance(a),luminance(b)));return (y+.05)/(x+.05)
def frame(s):
 assert re.fullmatch(r'[a-z0-9._:-]{1,256}',s)
 b=s.encode('ascii');return len(b).to_bytes(4,'big')+b
def seed(fields):return hmac.new(bytes(range(32)),b'void-game-seed-v1\0'+b''.join(map(frame,fields)),hashlib.sha256).hexdigest()
def canonical(o):
 def walk(x):
  if isinstance(x,dict):
   assert all(isinstance(k,str) and k.isascii() for k in x);[walk(v) for v in x.values()]
  elif isinstance(x,list):[walk(v) for v in x]
  elif isinstance(x,str):x.encode('utf-8','strict')
  else:assert x is None or type(x) in (bool,int)
 walk(o);return json.dumps(o,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode('utf-8')
def calculate():
 u=load('visual-design.json');n=load('npc-editorial-es.json');m=load('mission-generation.json');a=load('equipment-art-phase-c.json')
 c=u['semantic_colors'];surfaces=[c['--vui-'+k] for k in ('background','surface-navigation','surface','surface-elevated')]
 contrast={k:round(min(ratio(c['--vui-'+k],b) for b in surfaces),6) for k in ['text','text-muted','success','warning','danger','info','border-functional','border-color','focus-color']}
 assert all(contrast[k]>=4.5 for k in ['text','text-muted','success','warning','danger','info']) and contrast['border-functional']>=3 and contrast['focus-color']>=3
 rc={r:round(min(ratio(t['primary'],b) for b in surfaces),6) for r,t in u['software_themes'].items()};solid={r:round(ratio(t['primary'],c['--vui-on-primary']),6) for r,t in u['software_themes'].items()};assert min(rc.values())>=4.5 and min(solid.values())>=6
 names=n['name_pools'];pool_count=sum(len(p) for x in names.values() for p in x.values());combos=len(names['human']['given'])*len(names['human']['surname'])+99*len(names['nexari']['prefix'])+sum(len(names[r]['full']) for r in ['varkhan','aqualis','elyth','kryon']);assert pool_count==168 and combos==3048 and len(n['natal_greetings'])==36
 for x in names.values():
  for p in x.values():assert len(p)==len(set(p))==24
 ui_candidates=[x for f in u['candidate_families'].values() for x in f];assert len(ui_candidates)==len(set(ui_candidates))==49
 assert len(m['templates'])==len({x['code'] for x in m['templates']})==16 and sum(m['category_weights'].values())==sum(m['difficulty_weights'])==100
 assert sum(x['reward'] for x in m['initiation'])==5000
 cells=[x for s in a['sheets'] for x in s['cells']];assert len(cells)==len({x['code'] for x in cells})==58 and len(a['sheets'])==12
 for s in a['sheets']:
  assert sorted([x['index'] for x in s['cells']]+s['empty_cells'])==list(range(6))
  assert [x['tier'] for x in s['cells']]==list(range(3 if s['prefix']=='warp-multi' else 1,6))
 # P(Bin(5000, .01) >= 50), E[min(Bin, 50)] via lower-tail recurrence.
 p=.99**5000;lower=[]
 for k in range(50):
  lower.append(p);p*=((5000-k)/(k+1))*(.01/.99)
 prob=1-math.fsum(lower);expected=50-math.fsum((50-k)*p for k,p in enumerate(lower))
 key='ev1:trade:482:2026-12-14T12:05:00.000Z';digest=hashlib.sha256(key.encode('ascii')).hexdigest();fields=['event','trade','sha256:'+digest]
 v={'control':'\x00\b\t\n\f\r\x1f','unicode':'ñ/\u2028\u2029','quote':'"\\'};b=canonical(v);assert b==canonical(dict(reversed(list(v.items())))) and b'\\u0000' in b and b'\\u001f' in b and b'\\/' not in b
 return {'scope':'independent design only','minimum_contrasts':contrast,'racial_minimum_contrasts':rc,'racial_solid_text_contrasts':solid,'name_entries':pool_count,'name_combinations':combos,'greetings':36,'candidate_ui':49,'initial_ui':len(u['initial_components']),'visual_combinations':len(u['software_themes'])*len(u['cockpit_profiles'])*len(u['lighting'])*len(u['viewports'])*2,'mission_templates':16,'initiation_credits':5000,'art_sheets':12,'art_pending':58,'vestiges':{'expected_extractions_to_50':5000,'mean_owned_at_5000':round(expected,9),'prob_complete_at_5000':round(prob,9)},'rng':{'root_hex':bytes(range(32)).hex(),'daily_fields':['mission.daily','24','482','2026-12-14'],'daily_seed':seed(['mission.daily','24','482','2026-12-14']),'event_key':key,'event_fields':fields,'event_seed':seed(fields)},'canonical_example':{'value':v,'utf8_hex':b.hex(),'sha256':hashlib.sha256(b).hexdigest()}}
def validate_repository():
 # Only check immutable sources when explicitly running in repository. Published art may later change status, not code/path.
 c=load('components.json')['components'];a=load('equipment-art-phase-c.json');cells=[x for s in a['sheets'] for x in s['cells']];index={x['code']:x for x in c};assert len(index)==93
 for x in cells:
  model=index[x['code']];assert model['tier']==x['tier'] and model.get('art_status')=='published' and model.get('planned_image_path') is None and model.get('image_path')==x['path']
 assert a['status']=='published' and a['pending_assets']==0 and all(s['status']=='published' for s in a['sheets'])
 current=ROOT/'docs/technical/calculation-rules-current.md';rows=re.findall(r'^\| ([A-Z]+-\d\d) \|',current.read_text(encoding='utf-8'),re.M);assert len(rows)==len(set(rows))==119

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--check',action='store_true');p.add_argument('--standalone',action='store_true',help='Only independent reference, no historical repository dependencies');args=p.parse_args()
 if not __debug__:raise SystemExit('Do not use python -O')
 result=calculate();data=json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+'\n';out=HERE/'results.json'
 if args.check:
  assert out.read_bytes()==data.encode('utf-8'),'Reference results differ'
 else:out.write_text(data,encoding='utf-8')
 if not args.standalone:validate_repository()
 print('R01.7–9 reference OK; no production implementation tested.')
if __name__=='__main__':main()
