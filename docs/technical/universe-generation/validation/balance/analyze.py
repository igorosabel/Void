#!/usr/bin/env python3
"""T05.8D: analytical design checks, not production simulation."""
import argparse, json, math
from fractions import Fraction as F
from pathlib import Path

SYSTEMS=('sol','axiom','kharos','thalassa','aetheris','litharis')
DIFFICULTY={'terrestrial':(75,75),'desert':(75,90),'frozen':(90,90),'ocean':(100,75),'volcanic':(100,90),'rocky':(75,90),'jungle':(90,75),'swamp':(100,90),'toxic':(90,100),'radioactive':(100,100),'gas_giant':(None,75),'ice_giant':(None,90)}
EXTRACTION={'common':(60,20,40),'uncommon':(120,15,30),'rare':(180,8,16),'very_rare':(240,4,8),'exceptional':(300,1,5)}

def read(path):
    return json.loads(path.read_text(encoding='utf-8'))

def round6(x):
    return round(float(x),6)

def fill_actions(capacity,lo,hi,mult):
    # Expected number of sequential independent actions with last draw clipped to remaining cargo.
    outcomes=[math.floor(q*mult) for q in range(lo,hi+1)]
    assert min(outcomes)>0
    e=[F(0)]
    for c in range(1,capacity+1):
        e.append(1+sum(e[max(0,c-q)] for q in outcomes)/len(outcomes))
    return e[capacity]

def evaluate(root):
    common=read(root/'common.json'); catalog={r['code']:r for r in common['resource_catalog']}
    result=[]
    for code in SYSTEMS:
        s=read(root/f'{code}.json'); race=s['race_code']; bodies={b['code']:b for b in s['bodies']}; h=bodies[s['homeworld_code']]
        market=next(i for i in s['installations'] if i['type_code']=='market' and i['body_code']==h['code']); goods={g['resource_code']:g for g in market['goods']}
        m=F(2,100)+{'humans':F(5,100),'varkhan':F(-5,100)}.get(race,F(0))
        def extract(b, scenario=False):
            cap=90 if scenario and race=='elyth' else 100
            out=[]
            for deposit in b['resources']:
                r=catalog[deposit['resource_code']]; c=F(goods[r['code']]['coefficient']); price=math.floor(r['base_price']*c*F(80,100)*(1+m)); t,lo,hi=EXTRACTION[r['rarity']]; t=F(t*DIFFICULTY[b['body_type_code']][r['kind']=='gas'],100)
                mult=F(11,10) if scenario and ((race=='nexari' and r['kind']=='mineral') or (race=='aqualis' and r['kind']=='gas')) else F(1)
                expected=F(sum(math.floor(q*mult) for q in range(lo,hi+1)),hi-lo+1)
                fill=fill_actions(cap,lo,hi,mult)*t/60
                out.append({'resource':r['code'],'name_es':r['name_es'],'price_sell':price,'capacity':deposit['max_quantity'],'duration_s':round6(t),'cargo':cap,'mean_units_before_clipping':round6(expected),'credits_per_minute_sell_each_action':round6(expected*price*60/t),'expected_fill_minutes':round6(fill),'credits_per_minute_full_cargo_no_overhead':round6(cap*price/fill),'full_cargo_revenue':cap*price,'full_cargo_equivalents_per_reset':deposit['max_quantity']//cap})
            return sorted(out,key=lambda a:(-a['credits_per_minute_full_cargo_no_overhead'],a['resource']))
        rhome=F(h['orbital_radius_au']); entry=abs(F(s['entry_x_au'])); planets=[b for b in bodies.values() if b['body_kind']=='planet']; moons=[b for b in bodies.values() if b['body_kind']=='moon']
        outer=max(F(p['orbital_radius_au'])+max((F(b['orbital_radius_au']) for b in moons if b['parent_code']==p['code']),default=F(0)) for p in planets)
        def dist_bound(b):
            if b['parent_code']==h['code']:return F(b['orbital_radius_au'])
            return rhome+F(b['orbital_radius_au'])+(F(bodies[b['parent_code']]['orbital_radius_au']) if b['parent_code'] else 0)
        services=[]
        for i in s['installations']:
            if i['type_code'] in ('supply','workshop') and i['body_code']!=h['code']:
                b=bodies[i['body_code']]; services.append({'type':i['type_code'],'body':b['name'],'one_way_upper_bound_au':round6(dist_bound(b)),'best_resource_at_body_sold_at_home':extract(b)[0] if b['resources'] else None})
        native=extract(h); sensitivity=extract(h,True)
        ret=2*(rhome+outer)
        # Hypothetical consumption 1.5 u/UA, +10% human; 100 u tank. No actual catalog decision.
        cost=ret*F(3,2)*(F(11,10) if race=='humans' else 1)
        result.append({'system':s['name'],'race':race,'homeworld':h['name'],'type':h['body_type_code'],'reserves':sum(r['max_quantity'] for r in h['resources']),'base_value':sum(r['max_quantity']*catalog[r['resource_code']]['base_price'] for r in h['resources']),'home_extraction':native,'best_full_cargo_baseline':native[0],'best_full_cargo_sensitivity':sensitivity[0],'fuel_buy_price':{'veltrio':math.ceil(5*F(6,5)*(1-m)),'astralio':math.ceil(20*F(6,5)*(1-m))},'entry_distance_min_au':round6(entry-rhome),'entry_distance_max_au':round6(entry+rhome),'outer_round_trip_upper_bound_au':round6(ret),'hypothetical_outer_round_trip_fuel':round6(cost),'hypothetical_100_unit_tank_covers_bound':cost<=100,'services':services,'first_exploration_global_pool':{'min':(len(planets)-1)*500+len(moons)*200,'mean':(len(planets)-1)*750+len(moons)*350,'max':(len(planets)-1)*1000+len(moons)*500}})
    assert len(result)==6 and all(s['reserves']==47500 for s in result)
    return {'scope':'T05.8D analytical scenarios, not production balance','assumptions':{'personal_reputation':0,'own_affinity':20,'uniform_integer_yield':'proposed test assumption only','cargo_base':100,'sale':'NPC at own homeworld, no overhead, no competition, full stock of natural resources','sensitivity':'Nexari mineral and Aqualis gas +10%, floor per action; Elyth cargo -10%, other unresolved modifiers omitted','hypothetical_fuel':'100 Veltrio units, 1.5 u/UA, Humans +10% consumption; not approved'},'systems':result}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--homeworlds',type=Path,default=Path(__file__).resolve().parent/'../../homeworlds'); ap.add_argument('--output',type=Path); args=ap.parse_args()
    result=evaluate(args.homeworlds); out=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output:args.output.write_text(out,encoding='utf-8')
    else:print(out,end='')
if __name__=='__main__':main()
