#!/usr/bin/env python3
"""T05.8C statistical reference, not production. Python standard library only."""
import argparse, csv, hashlib, json, math, random, statistics
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
from void_rng import node_seed, below, integer, weighted, influence, shuffle, HOMES
P=Path(__file__).parent
MASTER=bytes(range(32)).hex()
R={r['code']:r for r in json.loads((P/'common.json').read_text())['resource_catalog']}
T=['terrestrial','desert','frozen','ocean','volcanic','rocky','jungle','swamp','toxic','radioactive','gas_giant','ice_giant']
G=['hydrogen','nitrogen','oxygen','methane','helium','argon','neon','xenon','etherion','nihilium']
Rarity={'common':45,'uncommon':30,'rare':15,'very_rare':8,'exceptional':2}
A={'very_scarce':(10,25),'scarce':(20,50),'normal':(40,100),'abundant':(20,150),'very_abundant':(10,200)}
STAR={'O':(1,4000000,15000000,30000,50000,2),'B':(3,1500000,5000000,10000,30000,2),'A':(5,900000,2000000,7500,10000,3),'F':(8,750000,1200000,6000,7500,3),'G':(16,550000,900000,5200,6000,4),'K':(22,350000,650000,3700,5200,5),'M':(38,80000,450000,2400,3700,5),'red_giant':(3,7000000,150000000,2500,5000,1),'white_dwarf':(2,4000,12000,5000,40000,6),'neutron':(1,10,16,100000,1000000,0),'black_hole':(1,10,200,None,None,0)}
ZONES=[(500,1500),(2500,6500),(2000,6000),(800,2500),(650,1800),(250,850),(200,700)]
BASE=[4,15,12,5,7,20,3,3,6,5,12,8]
ZONE=[(2,30,1),(20,10,4),(1,5,30),(1,30,3),(30,10,3),(20,10,10),(1,30,1),(2,20,2),(15,10,8),(15,10,10),(3,10,20),(1,5,30)]
PARENT=[{5:20,0:15},{5:20,1:20},{2:30},{3:20,2:15},{4:30,5:15},{5:20,1:15},{0:20,6:15},{3:20,7:20},{8:30},{9:30},{5:20,4:20,2:15},{2:30,5:15}]
# radius planet/moon, density (1e-4), temp, pressure (1e-6), water (1e-4 percent), radiation, toxicity
PHYS=[((3000,10000),(500,6000),(7500,12500),(-15,45),(600000,2000000),(20,80),(0,15),(0,10)),((1500,8000),(100,4000),(6500,12000),(-30,90),(10000,2000000),(0,5),(5,30),(0,20)),((1000,8000),(100,4000),(2000,6500),(-230,-20),(1000,3000000),(0,5),(0,25),(0,15)),((3000,12000),(500,5000),(4000,9000),(5,50),(800000,5000000),(85,100),(0,15),(0,15)),((1500,8000),(200,4000),(8000,14000),(80,600),(10000,20000000),(0,0),(10,45),(25,70)),((1000,7000),(50,3000),(5500,13500),(-180,200),(1000,500000),(0,2),(5,40),(0,25)),((3000,10000),(500,5000),(7000,11500),(15,45),(800000,3000000),(20,60),(0,15),(0,20)),((2500,9000),(400,4500),(5000,10000),(5,50),(800000,4000000),(40,90),(0,20),(10,45)),((1500,10000),(200,4000),(5000,13000),(-50,250),(100000,100000000),(0,30),(10,50),(70,100)),((1000,9000),(100,4000),(6000,15000),(-100,200),(1000,10000000),(0,20),(70,100),(10,60)),((25000,85000),None,(1000,3500),(-180,300),(1000000,1000000),None,(10,70),(30,90)),((15000,35000),None,(2000,4500),(-240,-80),(1000000,1000000),None,(5,50),(20,70))]
ATM=[100,70,55,100,100,20,100,100,100,65,100,100];STER=[1,4,5,2,1,5,1,2,3,3,1,2]
MC=[(3,6),(2,5),(1,4),(1,3),(3,6),(2,5),(2,4),(1,3),(1,4),(2,5),(0,0),(0,0)]
GC=[(2,4),(0,2),(0,3),(2,5),(1,3),(0,1),(2,5),(2,5),(2,5),(0,3),(4,8),(2,6)]
CC=[(2,6),(1,4),(1,5),(2,6),(2,5),(1,3),(2,6),(2,6),(2,7),(1,6),(5,9),(3,8)]
DOM=[{1:90,2:10},{1:60,5:30,3:10},{3:45,1:40,0:15},{1:80,2:20},{1:40,0:30,5:30},{5:50,1:30,4:20},{1:75,2:25},{1:50,3:40,2:10},{3:60,1:25,0:15},{5:40,4:35,1:25},{0:90,4:10},{0:60,3:30,4:10}]
PRES=['1442121111','1412142111','2414221122','1442121111','4412241212','1211242111','1442121111','1424121112','2214122224','2212442224','4214421112','4214221122']
PRIMARY=[(55,85),(65,95),(55,90),(55,85),(55,80),(65,95),(55,85),(55,80),(55,85),(55,90),(70,95),(60,90)]
FAC=dict(zip(G,[10,10,10,10,10,4,1,1,1,1])); AU=F(1495978707,10)
NAMES={r['name_es']:c for c,r in R.items()}
def matrix(file):
    with (P/file).open() as f:
        return [{NAMES[k]:int(v) for k,v in row.items() if k!='Cuerpo'} for row in csv.DictReader(f)]
MINERAL=matrix('resource-mineral-compatibilities.csv'); GAS=matrix('resource-gas-compatibilities.csv')
SHIP={'humans':'HU','nexari':'NX','varkhan':'VK','aqualis':'AQ','elyth':'EL','kryon':'KY'}
MODELS={r:[f'{p}-{i:02}' for i in range(1,7)] for r,p in SHIP.items()}
ALLMODELS=sorted(sum(MODELS.values(),[]))
IWEIGHTS={'market':30,'supply':25,'workshop':20,'mission':15,'shipyard':10}
TYPE_WEIGHTS=[{'ordinary':90,'sanctuary':8,'nul':2},{'ordinary':85,'sanctuary':10,'nul':5},{'ordinary':80,'sanctuary':10,'nul':10},{'ordinary':70,'sanctuary':10,'nul':20}]
DWEIGHTS=[40,30,15,10,5]
class RNG:
    def __init__(self,seed):self.seed=seed;self.used=set()
    def scope(self,s):
        assert s not in self.used,('duplicate scope',s);self.used.add(s);return s
    def i(self,s,a,b):return integer(self.seed,self.scope(s),a,b)
    def w(self,s,d):return weighted(self.seed,self.scope(s),list(d.items()))
    def n(self,s,w):return int(self.w(s,{f'n{i:02}':v for i,v in enumerate(w)})[1:])
    def chance(self,s,p):return self.i(s,0,99)<p
    def perm(self,s,x):return shuffle(self.seed,self.scope(s),x)
def reduced(d):
    divisor=math.gcd(*d.values());return {k:v//divisor for k,v in d.items()}

def band(x,y):
    d=min((x-hx)**2+(y-hy)**2 for hx,hy in HOMES.values());return 0 if d<=3600 else 1 if d<=22500 else 2 if d<=90000 else 3

def choose_resources(rng,scope,count,candidates):
    cand={k:v for k,v in candidates.items() if v>0};out=[]
    for i in range(count):
        assert cand,('insufficient resource candidates',scope,count,out)
        q=f'{scope}.{i}';rare=rng.w(q+'.rarity',{r:w for r,w in Rarity.items() if any(R[c]['rarity']==r for c in cand)})
        c=rng.w(q+'.resource',{c:w for c,w in cand.items() if R[c]['rarity']==rare});out.append(c);del cand[c]
    return out

def body(rng,s,t,rad,orbit,direction,moon,nul):
    ph=PHYS[t];density=rng.i(s+'.density',*ph[2]);gravity=(2*rad*density+6371)//(2*6371)
    temp2=sum(rng.i(s+f'.temperature.{i}',*ph[3]) for i in (0,1));radn=rng.i(s+'.radiation',*ph[6]);water=None if ph[5] is None else rng.i(s+'.water',ph[5][0]*10000,ph[5][1]*10000)
    rings=False if moon else rng.chance(s+'.has_rings',40 if t==10 else 30 if t==11 else 3)
    phase=rng.i(s+'.orbit.phase',0,6283185);period=max(180000,min(600000,150000+6*orbit)) if moon else max(300000,min(1800000,240000+120*orbit))
    sterile=rng.chance(s+'.resources.sterile',STER[t]);has_atm=rng.chance(s+'.atmosphere.exists',ATM[t]);atm={};pressure=0;tox=None;gas_count=0
    available=[g for g in G if nul or g!='nihilium'];extractable={g for g in available if GAS[t][g]>0}
    if has_atm:
        gas_count=rng.i(s+'.resources.gas_count',*GC[t]);C=rng.i(s+'.atmosphere.component_count',max(CC[t][0],gas_count),CC[t][1]);assert C<=len(available)
        def viable(selected):
            holes=C-len(selected);left=set(available)-set(selected);return len(left)>=holes and len(set(selected)&extractable)+min(holes,len(left&extractable))>=gas_count
        dom=rng.w(s+'.atmosphere.primary_gas',{G[i]:w for i,w in DOM[t].items() if G[i] in available and viable([G[i]])});sel=[dom]
        for i in range(C-1):
            sel.append(rng.w(s+f'.atmosphere.secondary_gases.{i}',{g:int(PRES[t][G.index(g)]) for g in available if g not in sel and viable(sel+[g])}))
        if C==1:atm={dom:1000000}
        else:
            primary=rng.i(s+'.atmosphere.primary_concentration',PRIMARY[t][0]*10000,PRIMARY[t][1]*10000);atm={dom:primary};scores={g:rng.i(s+'.atmosphere.secondary_concentrations.'+g,1,100)*FAC[g] for g in sel[1:]};total=sum(scores.values());rest=1000000-primary-100*(C-1)
            for g,w in scores.items():atm[g]=100+rest*w//total
            for g in sorted(scores,key=lambda g:(-(rest*scores[g]%total),g))[:1000000-sum(atm.values())]:atm[g]+=1
        assert sum(atm.values())==1000000 and all(v>=100 for v in atm.values()) and max(atm,key=atm.get)==dom
        pressure=rng.i(s+'.atmosphere.pressure',*ph[4]);tox=rng.i(s+'.toxicity',*ph[7]);assert len(atm.keys()&extractable)>=gas_count
    resources={}
    if not sterile:
        mc=rng.i(s+'.resources.mineral_count',*MC[t]);minerals=choose_resources(rng,s+'.resources.mineral_selection',mc,{c:w for c,w in MINERAL[t].items() if nul or not R[c]['nul_only']})
        gases=choose_resources(rng,s+'.resources.gas_selection',gas_count,{c:GAS[t][c] for c in atm})
        for c in minerals+gases:
            a=rng.w(s+'.resources.abundance.'+c,{k:v[0] for k,v in A.items()});q=R[c]['base_quantity']*A[a][1]*(75 if rad<2500 else 100 if rad<=10000 else 150)//10000;assert q>0;resources[c]=(a,q)
        assert len(resources)==mc+gas_count
    assert bool(resources)!=sterile and not (set(resources)&{g for g in G if g not in atm})
    assert nul or not ({'umbracite','nihilium'}&(set(resources)|set(atm)))
    return dict(id=s,t=t,rad=rad,orbit=orbit,direction=direction,phase=phase,period=period,gravity=gravity,temp2=temp2,water=water,radiation=radn,toxicity=tox,pressure=pressure,rings=rings,atm=atm,sterile=sterile,res=resources)

def generate(x,y,protected=False,master=MASTER):
    rng=RNG(node_seed(master,str(x),str(y)));b=band(x,y);weights=TYPE_WEIGHTS[b].copy()
    if protected:weights['ordinary']+=weights['nul'];weights['nul']=0
    typ=rng.w('system.type',weights);race=rng.w('system.race',influence(str(x),str(y))) if typ=='ordinary' else 'nul' if typ=='nul' else None;difficulty=rng.n('system.nul_difficulty',DWEIGHTS)+1 if typ=='nul' else None
    nstar=rng.n('stars.count',[0,75,20,5]);stars=[]
    for i in range(1,nstar+1):
        s=f'star.{i}';k=rng.w(s+'.type',{k:v[0] for k,v in STAR.items()});v=STAR[k];stars.append((k,rng.i(s+'.radius',v[1],v[2]),None if v[3] is None else rng.i(s+'.temperature',v[3],v[4])))
    prof=min(STAR[k][5] for k,_,_ in stars);maxstar=max(r for _,r,_ in stars);n=rng.n('planets.count',[3,5,8,12,16,18,15,10,7,4,2]);direction=1 if rng.chance('planets.direction',50) else -1;orbits=[];bodies=[];outer=0
    for i in range(1,n+1):
        s=f'planet.{i}.orbit.radius'
        if not orbits:
            a=max(F(1,4),3*maxstar/AU)*1000;orbits.append(rng.i(s,math.ceil(a),math.floor(a+400)))
        else:orbits.append((6*orbits[-1]+2)//5+rng.i(s,250,800))
    assert all(0<o<=40000 for o in orbits) and orbits==sorted(set(orbits))
    for j,o in enumerate(orbits):
        s=f'planet.{j+1}';zone=0 if o<=ZONES[prof][0] else 1 if o<=ZONES[prof][1] else 2
        factor={9:30,8:15,0:4,3:4,6:4,7:4} if prof==0 else {4:15,1:15} if prof==1 else {9:15} if prof==6 else {}
        w={k:BASE[i]*ZONE[i][zone]*factor.get(i,10) for i,k in enumerate(T)};t=T.index(rng.w(s+'.type',reduced(w)));rad=rng.i(s+'.radius',*PHYS[t][0]);p=body(rng,s,t,rad,o,direction,False,typ=='nul');p['zone']=zone;p['parent']=None;bodies.append(p);outer=max(outer,o*1000)
        count=rng.n(s+'.moons.count',[40,25,15,10,7,3] if t<10 else [15,20,20,20,15,10]);p['moon_count']=count
        if count:
            gaps=([o-orbits[j-1]] if j else [])+([orbits[j+1]-o] if j+1<n else []);a=max(F(2000),3*rad/AU*1000000);z=min(F(80000),F(o*100),F(min(gaps)*100) if gaps else F(80000));assert z>a
            prev=0
            for k in range(count):
                m=s+f'.moon.{k+1}';lo=math.ceil(a+(F(k)+F(1,5))*(z-a)/count);hi=math.floor(a+(F(k)+F(4,5))*(z-a)/count);orb=rng.i(m+'.orbit.radius',lo,hi);assert orb>prev;prev=orb
                mt=T.index(rng.w(m+'.type',reduced({code:BASE[i]*ZONE[i][zone]*PARENT[t].get(i,10) for i,code in enumerate(T[:10]) if PHYS[i][1][0]<=rad*3//5})));mr=rng.i(m+'.radius',PHYS[mt][1][0],min(PHYS[mt][1][1],rad*3//5));md=direction if rng.chance(m+'.orbit.same_direction',90) else -direction;mb=body(rng,m,mt,mr,orb,md,True,typ=='nul');mb['parent']=s;mb['zone']=zone;bodies.append(mb);outer=max(outer,o*1000+orb)
    entry=max(1000000,math.ceil(3*maxstar/AU*1000000),outer+500000)
    solids=[v for v in bodies if v['t']<10];inst=[];used=set();allres=set().union(*(v['res'] for v in bodies));portraits=defaultdict(set)
    eligible=0
    if typ!='nul':
        byid={v['id']:v for v in solids};order=rng.perm('installations.body_order',[v['id'].replace('.','_') for v in solids]);back={v['id'].replace('.','_'):v['id'] for v in solids}
        for oid in order:
            v=byid[back[oid]];s=v['id']+'.installations';p=15 if typ=='sanctuary' else 10
            if not rng.chance(s+'.eligible',p):continue
            eligible+=1;count=rng.n(s+'.count',[0,60,25,10,4,1]);choices={k:w for k,w in IWEIGHTS.items() if k not in used}
            for i in range(min(count,len(choices))):
                it=rng.w(s+f'.selection.{i}',choices);del choices[it];used.add(it);a=v['id']+'.installation.'+it;data={'type':it,'body':v['id'],'architecture':race if race else rng.w(a+'.architecture',{k:1 for k in HOMES})};npc=[]
                for role in ['responsible']+(['informant'] if it=='mission' and rng.chance(a+'.npc.informant.exists',50) else []):
                    q=a+'.npc.'+role;nr=race if race else rng.w(q+'.race',{k:1 for k in HOMES});pool=[f'npc-{j:02}' for j in range(1,13)];available=[c for c in pool if c not in portraits[nr]] or pool;pic=rng.w(q+'.portrait',{k:1 for k in available});portraits[nr].add(pic);npc.append((nr,pic,rng.n(q+'.personality',[1]*6)))
                data['npc']=npc
                if it=='market':
                    count=rng.i(a+'.catalog.product_count',1,8);products=choose_resources(rng,a+'.catalog.product_selection',count,{c:4 if c in v['res'] else 2 if c in allres else 1 for c in R if not R[c]['nul_only']});data['goods']={}
                    for c in R:
                        limits=(5000,12000) if c in v['res'] else (7000,16000) if c in allres else (10000,20000);q=({'common':2000,'uncommon':1000,'rare':400,'very_rare':100,'exceptional':20}[R[c]['rarity']]*rng.i(a+'.catalog.base_quantity.'+c,5000,20000)//10000) if c in products else 0;data['goods'][c]=(q,rng.i(a+'.catalog.price_coefficient.'+c,*limits));assert not R[c]['nul_only'] or q==0
                elif it=='supply':data['goods']={f:(base*rng.i(a+'.catalog.base_quantity.'+f,5000,20000)//10000,rng.i(a+'.catalog.price_coefficient.'+f,5000,20000)) for f,base in [('veltrio',10000),('astralio',5000)]}
                elif it=='workshop':
                    cat=rng.n(a+'.catalog.category',[50,25,15,8,2])+1;data['category']=cat;data['requested']=rng.i(a+'.catalog.product_count',*[(3,8),(5,12),(8,16),(10,20),(12,25)][cat-1]);data['repair']=rng.i(a+'.catalog.repair_coefficient',8000,12000);data['ship_coefficients']={c:rng.i(a+'.catalog.ship_coefficient.'+c,8000,12000) for c in ALLMODELS}
                    # No inventar catálogo final de componentes. Se simulan las cantidades solicitadas y reparación, no identidades/stock de componentes.
                elif it=='shipyard':
                    count=rng.i(a+'.catalog.model_count',1,6);pools={k:v.copy() for k,v in MODELS.items()};models=[]
                    for j in range(count):
                        q=a+f'.catalog.model_selection.{j}';available=[k for k,v in pools.items() if v]
                        if race:
                            local=[k for k in available if k==race];other=[k for k in available if k!=race];group=rng.w(q+'.group',dict(([('local',70)] if local else [])+([('other',30)] if other else [])));available=local if group=='local' else other
                        manufacturer=rng.w(q+'.manufacturer',{k:1 for k in available});model=rng.w(q+'.class_model',{k:1 for k in pools[manufacturer]});models.append(model);pools[manufacturer].remove(model)
                    data['goods']={c:(rng.i(a+'.catalog.base_quantity.'+c,1,3) if c in models else 0,rng.i(a+'.catalog.price_coefficient.'+c,8000,12000)) for c in ALLMODELS}
                inst.append(data)
    assert len(inst)<=5 and len(inst)==len(used) and (typ!='nul' or not inst)
    assert all(next(v for v in bodies if v['id']==d['body'])['t']<10 for d in inst)
    return dict(x=x,y=y,band=b,type=typ,race=race,difficulty=difficulty,stars=stars,profile=prof,bodies=bodies,entry=entry,installations=inst,eligible=eligible,scopes=len(rng.used))

def summary(jobs):
    out=defaultdict(Counter);examples={};dig=hashlib.sha256()
    for x,y in jobs:
        d=generate(x,y);b=d['band'];t=d['type'];bs=d['bodies'];ins=d['installations'];p=[v for v in bs if v['parent'] is None];m=[v for v in bs if v['parent'] is not None];n=len(bs);s=sum(v['t']<10 for v in bs);a=sum(bool(v['atm']) for v in bs);ster=sum(v['sterile'] for v in bs);res=[(c,ab,q) for v in bs for c,(ab,q) in v['res'].items()];nres=len(res)
        out['totals'].update({'systems':1,'stars':len(d['stars']),'planets':len(p),'moons':len(m),'bodies':n,'solid':s,'atmospheres':a,'sterile':ster,'deposits':nres,'capacity':sum(q for _,_,q in res),'installations':len(ins),'npc':sum(len(v['npc']) for v in ins),'scopes':d['scopes'],'empty_systems':not n,'no_installations':not ins,'systems_with_resources':bool(res)})
        out['star_count'][str(len(d['stars']))]+=1;out['planet_count'][str(len(p))]+=1;out['body_count'][str(n)]+=1;out['installation_count'][str(len(ins))]+=1;out['type'][t]+=1;out[f'band_{b}'][t]+=1;out['profiles'][str(d['profile'])]+=1;out['race'][str(d['race'])]+=1
        if t=='ordinary':out['expected_race'].update({k:w/sum(influence(str(x),str(y)).values()) for k,w in influence(str(x),str(y)).items()})
        if d['difficulty']:out['difficulty'][str(d['difficulty'])]+=1
        for k,r,temp in d['stars']:out['star_type'][k]+=1
        for v in bs:
            k=T[v['t']];o=out['body_'+k];o.update({'count':1,'atmospheres':bool(v['atm']),'sterile':v['sterile'],'minerals':sum(R[c]['kind']=='mineral' for c in v['res']),'gases':sum(R[c]['kind']=='gas' for c in v['res']),'capacity':sum(q for _,q in v['res'].values()),'atmospheric_components':len(v['atm']),'rings':v['rings']})
            out['planet_type' if v['parent'] is None else 'moon_type'][k]+=1
            if v['parent'] is None:out['moons_giant' if v['t']>=10 else 'moons_solid'][str(v['moon_count'])]+=1
            if v['parent']:out['moon_direction']['same' if v['direction']==next(z['direction'] for z in p if z['id']==v['parent']) else 'opposite']+=1
            if v['atm']:out['dominant_'+k][max(v['atm'],key=v['atm'].get)]+=1
            for c in v['atm']:out['atmospheric_gas'][c]+=1
        for c,ab,q in res:out['rarity'][R[c]['rarity']]+=1;out['abundance'][ab]+=1;out['resource'][c]+=1;out['capacity_resource'][c]+=q;out['resource_kind'][R[c]['kind']]+=1
        out['systems_resource'].update(set(c for c,_,_ in res));out['system_type_'+t].update({'systems':1,'with_installations':bool(ins),'with_resources':bool(res),'solid':s,'bodies':n,'deposits':nres,'installations':len(ins),'eligible':d['eligible'],'expected_with_installations':0 if t=='nul' else 1-(.85 if t=='sanctuary' else .90)**s,'expected_eligible':0 if t=='nul' else s*(.15 if t=='sanctuary' else .1)})
        if t=='nul':out['nul_exclusives'].update({'umbracite':any(c=='umbracite' for c,_,_ in res),'nihilium':any(c=='nihilium' for c,_,_ in res),'either':any(c in ('umbracite','nihilium') for c,_,_ in res)})
        for v in ins:
            it=v['type'];out['installation_type'][it]+=1;out['npc_race'].update(z[0] for z in v['npc']);out['npc_personality'].update(str(z[2]) for z in v['npc'])
            if it=='mission':out['mission'].update({'centres':1,'informants':len(v['npc'])-1})
            if it in ('market','supply','shipyard'):
                goods=v['goods'];stock={c:q for c,(q,coef) in goods.items() if q};out[it+'_counts'][str(len(stock))]+=1;out[it+'_stock'].update({'total':sum(stock.values()),'products':len(stock),'catalogues':1,'coefficient_rows':len(goods)})
                if it=='market':out['market_rarity'].update(R[c]['rarity'] for c in stock)
                if it=='shipyard' and t=='ordinary':out['shipyard_local'].update({'models':len(stock),'local':sum(c in MODELS[d['race']] for c in stock)})
            if it=='workshop':out['workshop_category'][str(v['category'])]+=1;out['workshop_requested'][str(v['category'])]+=v['requested']
        if t not in examples or n>len(examples[t]['bodies']):examples[t]=d
        dig.update(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()+b'\n')
    return {k:dict(v) for k,v in out.items()},examples,dig.hexdigest()

def main():
    a=argparse.ArgumentParser();a.add_argument('--per-band',type=int,default=2000);a.add_argument('--workers',type=int,default=4);args=a.parse_args();assert args.per_band>0
    topo=json.loads((P/'topology.json').read_text());home=set(HOMES.values());neighbors=set()
    for u,v in topo['edges']:
        u,v=tuple(u),tuple(v)
        if u in home:neighbors.add(v)
        if v in home:neighbors.add(u)
    assert len(neighbors)==18
    # Spatial sampling only: separate PRNG, reproducible; artificial sample not a legal simultaneous galaxy.
    pr=random.Random(582026);buckets=[[] for _ in range(4)];seen=home|neighbors
    while min(map(len,buckets))<args.per_band:
        x,y=pr.randint(-1000,1400),pr.randint(-800,1600);b=band(x,y)
        if len(buckets[b])<args.per_band and (x,y) not in seen:buckets[b].append((x,y));seen.add((x,y))
    chunks=buckets # fixed ordering/digests independent of workers
    if args.workers==1:results=list(map(summary,chunks))
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as e:results=list(e.map(summary,chunks))
    merged=defaultdict(Counter);examples={};digests=[]
    for counts,ex,d in results:
        for k,v in counts.items():merged[k].update(v)
        for k,v in ex.items():
            if k not in examples or len(v['bodies'])>len(examples[k]['bodies']):examples[k]=v
        digests.append(d)
    protect=Counter()
    for i in range(100):
        master=hashlib.sha256(f'void-protected-test-{i}'.encode()).hexdigest()
        for x,y in sorted(neighbors):
            rng=RNG(node_seed(master,str(x),str(y)));w=TYPE_WEIGHTS[band(x,y)].copy();w['ordinary']+=w['nul'];w['nul']=0;k=rng.w('system.type',w);assert k!='nul';protect[k]+=1
    # Replay full examples, not just HMAC values.
    for v in examples.values():assert generate(v['x'],v['y'])==v
    result={'sample_per_band':args.per_band,'public_test_master':MASTER,'coordinate_sampling_seed':582026,'protected_neighbor_classifications':dict(protect),'band_content_sha256':digests,'counts':{k:dict(v) for k,v in sorted(merged.items())},'examples':{k:{'coordinates':[v['x'],v['y']],'bodies':len(v['bodies']),'scopes':v['scopes']} for k,v in examples.items()},'scope':'content reference, excludes final workshop component catalogue and NPC names/biographies; not topology simulation or production certification'}
    (P/'simulation-results.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');(P/'sample-systems.json').write_text(json.dumps(examples,indent=2,sort_keys=True)+'\n');print(json.dumps(result['counts']['totals'],indent=2));print('VALIDATION OK')
if __name__=='__main__':main()
