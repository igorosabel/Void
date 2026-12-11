#!/usr/bin/env python3
"""Validación de datos declarativos de diseño. No usa BD ni modifica archivos."""
import argparse
import csv
import json
from collections import Counter
from decimal import Decimal as D
from pathlib import Path

HERE=Path(__file__).resolve().parent
SYSTEMS={'sol':(0,0,'humans','tierra',8,12,1),'axiom':(400,0,'nexari','nexum',5,8,2),'kharos':(680,460,'varkhan','varkara',6,8,1),'thalassa':(480,800,'aqualis','neridia',6,9,1),'aetheris':(-60,800,'elyth','elyria',7,9,1),'litharis':(-260,460,'kryon','krysal',6,8,1)}
TYPES={'rocky':('Rocoso',2,5,0,1),'toxic':('Tóxico',1,4,2,5),'terrestrial':('Terrestre',3,6,2,4),'desert':('Desértico',2,5,0,2),'gas_giant':('Gigante gaseoso',0,0,4,8),'ice_giant':('Gigante helado',0,0,2,6),'volcanic':('Volcánico',3,6,1,3),'frozen':('Helado',1,4,0,3),'radioactive':('Radiactivo',2,5,0,3),'ocean':('Oceánico',1,3,2,5),'jungle':('Selvático',2,4,2,5),'swamp':('Pantanoso',1,3,2,5)}
GIANTS={'gas_giant','ice_giant'}
EXPECTED_STERILE={'sol':'deimos','axiom':'mekra','kharos':'drax','thalassa':'naia','aetheris':'nyxara','litharis':'onyx'}

def check(ok,msg):
 if not ok: raise ValueError(msg)

def load(name):return json.loads((HERE/name).read_text(encoding='utf-8'))

def unique(rows,key,label):
 result={r[key]:r for r in rows}
 check(len(result)==len(rows),f'{label}: clave repetida {key}')
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--matrices',type=Path,default=HERE.parent);args=p.parse_args()
 matrices={}
 for typ in ['mineral','gas']:
  with (args.matrices/f'resource-{typ}-compatibilities.csv').open(encoding='utf-8',newline='') as f:matrices[typ]={r['Cuerpo']:r for r in csv.DictReader(f)}
 common=load('common.json');catalog=unique(common['resource_catalog'],'code','recursos');ab=unique(common['abundances'],'code','abundancias');check(len(catalog)==25 and len(ab)==5,'catálogos')
 check(sum(a['generation_weight'] for a in ab.values())==100,'abundancias')
 summary=load('validation-summary.json');tot=Counter();ex=Counter();global_resources=set();allships=set()
 for code,(x,y,race,hn,np,nm,ns) in SYSTEMS.items():
  s=load(code+'.json');lab=s['name'];check(s['code']==code and s['coordinates']=={'x':x,'y':y} and s['original_designation']==f'S#{x}#{y}' and s['race_code']==race and s['system_type']=='home' and s['homeworld_code']==hn,lab+' identidad')
  stars=unique(s['stellar_objects'],'code',lab+' estrellas');check(len(stars)==ns and sorted(a['position_index'] for a in stars.values())==list(range(1,ns+1)),lab+' estrellas')
  b=unique(s['bodies'],'code',lab+' cuerpos');planets=[z for z in b.values() if z['body_kind']=='planet'];moons=[z for z in b.values() if z['body_kind']=='moon'];check(len(planets)==np and len(moons)==nm and len(b)==np+nm and hn in b and b[hn]['body_kind']=='planet',lab+' inventario')
  for parent in [None]+[z['code'] for z in planets]:
   sib=sorted([z for z in b.values() if z['parent_code']==parent],key=lambda z:D(z['orbital_radius_au']));check([z['orbital_index'] for z in sib]==list(range(1,len(sib)+1)),lab+' índices orbitales');check(len({D(z['orbital_radius_au']) for z in sib})==len(sib),lab+' radios orbitales duplicados')
  ext=max(D(z['orbital_radius_au'])+max([D(m['orbital_radius_au']) for m in moons if m['parent_code']==z['code']] or [D(0)]) for z in planets);check(D(s['entry_x_au'])==-max(D(1),D(3)*max(D(z['radius_km']) for z in stars.values())/D('149597870.7'),ext+D('.5')) and D(s['entry_y_au'])==0,lab+' entrada')
  found=set();sterile=[];counts=Counter();qty=Counter();home_qty=home_value=total_value=atm_count=0;by_rare=Counter();qty_rare=Counter()
  for z in b.values():
   label=lab+'/'+z['name'];ty=z['body_type_code'];span=TYPES[ty];rad=z['radius_km'];orb=D(z['orbital_radius_au']);moon=z['body_kind']=='moon';check(rad>0 and orb>0 and z['orbital_direction'] in (-1,1) and 0<=z['orbital_phase_deg']<360 and z['orbital_epoch_at']=='2026-01-01T00:00:00Z',label+' órbita')
   expected=int((max(180,min(600,150+6000*orb)) if moon else max(300,min(1800,240+120*orb)))*1000);check(z['orbital_period_ms']==expected,label+' periodo')
   if moon:check(z['parent_code'] in b and b[z['parent_code']]['body_kind']=='planet' and ty not in GIANTS and rad<=D('.6')*b[z['parent_code']]['radius_km'] and not z['has_rings'],label+' luna')
   else:check(z['parent_code'] is None,label+' padre')
   sz,sm=('small',D('.75')) if rad<2500 else ('medium',D(1)) if rad<=10000 else ('large',D('1.5'));check(z['resource_body_size_code']==sz,label+' tamaño')
   a=unique(z['atmosphere'],'resource_code',label+' atmósfera');r=unique(z['resources'],'resource_code',label+' yacimientos')
   if a:
    atm_count+=1;check(sum(D(v['concentration_pct']) for v in a.values())==100 and D(z['pressure_atm'])>0 and z['toxicity_level'] is not None,label+' atmósfera')
    check(all(k in catalog and catalog[k]['kind']=='gas' and not catalog[k]['nul_only'] and D(v['concentration_pct'])>=D('.01') for k,v in a.items()),label+' componentes atmosféricos')
   else:check(D(z['pressure_atm'])==0 and z['toxicity_level'] is None,label+' vacío')
   check(D(z['gravity_g'])>0 and D(z['pressure_atm'])>=0 and 0<=D(z['radiation_level'])<=100 and (z['toxicity_level'] is None or 0<=D(z['toxicity_level'])<=100),label+' propiedades')
   if ty in GIANTS:check(z['surface_water_pct'] is None and D(z['pressure_atm'])==1,label+' gigante')
   else:check(z['surface_water_pct'] is not None and 0<=D(z['surface_water_pct'])<=100,label+' agua')
   if not r:sterile.append(z['code'])
   c=Counter()
   for k,v in r.items():
    q=catalog[k];kind=q['kind'];check(not q['nul_only'] and int(matrices[kind][span[0]][q['name_es']])>0 and (kind!='gas' or k in a),label+' incompatibilidad '+k)
    expected_q=int(D(q['base_quantity'])*D(ab[v['abundance_code']]['multiplier'])*sm);check(v['max_quantity']==expected_q and expected_q>0,label+' capacidad '+k)
    found.add(k);global_resources.add(k);counts[kind]+=1;c[kind]+=1;qty[kind]+=expected_q;by_rare[q['rarity']]+=1;qty_rare[q['rarity']]+=expected_q;total_value+=expected_q*q['base_price']
    if z['code']==hn:home_qty+=expected_q;home_value+=expected_q*q['base_price'];check(q['rarity'] in ('common','uncommon'),label+' rareza natal')
    if q['rarity']=='exceptional':ex[k]+=1
   if r:check(span[1]<=c['mineral']<=span[2] and ((span[3]<=c['gas']<=span[4]) if a else c['gas']==0),label+' número de recursos')
  check(sterile==[EXPECTED_STERILE[code]],lab+' estéril');check(len(found)==22 and {k for k,v in catalog.items() if v['rarity']=='common'}<=found,lab+' variedad')
  h=b[hn]['resources'];check(len(h)==6 and home_qty==47500 and {catalog[r['resource_code']]['kind'] for r in h}=={'mineral','gas'},lab+' recursos natales')
  ins=unique(s['installations'],'code',lab+' instalaciones');npcs=unique(s['npcs'],'code',lab+' NPC');check(len(ins)==len(npcs)==8,lab+' instalaciones/NPC');check(Counter(i['type_code'] for i in ins.values() if i['body_code']==hn)==Counter(['market','shipyard','workshop','supply','mission_center','bazar']),lab+' servicios natales')
  check(Counter(i['type_code'] for i in ins.values() if i['body_code']!=hn)==Counter(['supply','workshop']),lab+' adicionales')
  check(all(i['body_code'] in b and b[i['body_code']]['body_type_code'] not in GIANTS for i in ins.values()),lab+' ubicación instalaciones')
  for i in ins.values():
   roles=sorted(n['role_code'] for n in npcs.values() if n['installation_code']==i['code']);expected_roles={'market':['merchant'],'shipyard':['ship-dealer'],'workshop':['engineer'],'supply':['supplier'],'mission_center':['informant','mission-agent'],'bazar':[]};check(roles==expected_roles[i['type_code']],lab+' roles')
   if i['type_code']=='market':
    goods=unique(i['goods'],'resource_code',lab+' mercado');check(set(goods)==set(catalog),lab+' catálogo mercado');home_set={v['resource_code'] for v in h}
    for k,g in goods.items():check(g['base_quantity']==common['market_base_quantities'].get(k,0) and g['coefficient']==('0.9000' if k in home_set else '1.1000' if k in found else '1.5000'),lab+' stock/coef '+k)
   if i['type_code']=='shipyard':
    models=unique(i['models'],'model_code',lab+' astillero');check(len(models)==36 and sum(m['base_quantity']>0 for m in models.values())==6 and all(m['base_quantity']==(3 if k.startswith(s['initial_ship_model_code'][:2]+'-') else 0) and m['coefficient']=='1.0000' and not k.startswith('NL-') for k,m in models.items()),lab+' astillero');allships.update(models)
   if i['type_code']=='workshop':check(i['catalog_template']==('home_workshop' if i['body_code']==hn else 'secondary_workshop'),lab+' taller')
   if i['type_code']=='supply':
    fuel=unique(i['goods'],'fuel_code',lab+' combustibles');check(set(fuel)=={'veltrio','astralio'} and i['emergency_service_homeworld_only']==(i['body_code']==hn),lab+' abastecimiento');check(fuel['veltrio']['base_quantity']==(10000 if i['body_code']==hn else 5000) and fuel['astralio']['base_quantity']==(5000 if i['body_code']==hn else 2500) and all(f['coefficient']==('1.0000' if i['body_code']==hn else '1.1000') for f in fuel.values()),lab+' stock abastecimiento')
  check(all(n['installation_code'] in ins and n['race_code']==race for n in npcs.values()),lab+' NPC referencia')
  check(len({n['portrait_path'] for n in npcs.values()})==8,lab+' retratos duplicados')
  actual=dict(stars=ns,planets=np,moons=nm,atmospheres=atm_count,minerals=counts['mineral'],gases=counts['gas'],deposits=sum(counts.values()),units=sum(qty.values()),base_value=total_value,rarities=dict(by_rare),quantity_by_rarity=dict(qty_rare),home_units=home_qty,home_value=home_value,distinct=len(found),missing=sorted(set(catalog)-found),entry_x=s['entry_x_au'],sterile=len(sterile),installations=len(ins),npcs=len(npcs));check(actual==summary[lab],lab+' resumen no coincide')
  for k in ['stars','planets','moons','atmospheres','minerals','gases','deposits','units','base_value','home_units','installations','npcs','sterile']:tot[k]+=actual[k]
  print(f'{lab}: {len(b)} cuerpos, {actual["deposits"]} yacimientos, {actual["units"]} unidades; OK')
 check(len(global_resources)==23 and ex==Counter({'krysalite':4,'asterite':4,'etherion':4}) and len(allships)==36,'totales globales/recursos excepcionales')
 print('TOTALES:',dict(tot));print('VALIDACIÓN NATAL OK (datos de diseño, sin simulación ni BD).')

if __name__=='__main__':main()
