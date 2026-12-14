#!/usr/bin/env python3
"""Independent design reference. Python 3.10+, standard library only; no DB."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import math
import sys

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent.parent
MICRO = 10**6
NANO = 10**9


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads(path.read_text(encoding='utf-8'), parse_float=F)


def ceil(x):
    return -(-x.numerator // x.denominator)


def half_up(x, scale):
    require(x >= 0, 'Nonnegative quantity required')
    return F(math.floor(x * scale + F(1, 2)), scale)


def scaled(x, scale):
    x = F(x) * scale
    require(x.denominator == 1, 'Unrepresentable quantity')
    return x.numerator


def text(x, scale=MICRO):
    n = scaled(x, scale)
    sign = '-' if n < 0 else ''
    a, b = divmod(abs(n), scale)
    return f'{sign}{a}.{b:0{len(str(scale))-1}d}'


def fuel(distance, rate):
    return max(1, ceil(F(distance) * F(rate) * MICRO))


def duration(distance, speed):
    return max(1000, ceil(F(distance) / F(speed) * 1000))


def galactic_distance(dx, dy):
    d2 = dx*dx + dy*dy
    require(100 <= d2 <= 900, 'Not a valid connection')
    squared = d2 * NANO**2
    lower = math.isqrt(squared)
    # Compare squared distances to exact midpoint; never binary float.
    return F(lower + (4*squared >= (2*lower+1)**2), NANO)


def strike(attacker, defender):
    a, fs, fc = attacker['attack'], attacker['fs'], attacker['fc']
    s = min(defender['shield'], a * fs)
    remaining = max(F(0), a - s/fs)
    h = min(defender['hull'], max(F(1), remaining*fc*(1-defender['armor']))) if remaining > 0 else F(0)
    defender['shield'] -= min(defender['shield'], half_up(s, MICRO))
    defender['hull'] -= min(defender['hull'], half_up(h, MICRO))


def run():
    ship = read(DOCS/'catalogs/ship-stats.json')
    comp = read(DOCS/'catalogs/components.json')
    races = read(DOCS/'catalogs/race-modifiers.json')
    nav = read(HERE/'navigation-inputs.json')
    models, nul, components = ship['playable'], ship['nul'], comp['components']
    codes = {c['code']: c for c in components}
    lookup = {(r['race_code'], r['modifier_code']): F(r['value']) for r in races['modifiers']}
    neutral = {r['code']: F(r['neutral']) for r in races['definitions']}
    def race(r, k): return lookup.get((r, k), neutral[k])
    def effective(model, owner, k, base): return F(base)*F(model[k])*race(owner,k)
    attrs = [k for k in neutral if k not in ('trade_bonus','repair_cost_multiplier')]
    require(len(models)==36 and len(nul)==5 and len({m['code'] for m in models+nul})==41, 'Ship counts')
    require(len(lookup)==16 and len(neutral)==12, 'Race counts')
    require(Counter(x['provenance'] for x in races['modifiers'])=={'recovered':7,'reconstructed':9}, 'Race provenance')
    require(len(codes)==93 and len(components)==93, 'Component counts')
    require(Counter(c['tier'] for c in components)=={1:18,2:18,3:19,4:19,5:19}, 'Tier counts')
    require(Counter(c['art_status'] for c in components)=={'published':93}, 'Art counts (phase C published)')
    require(Counter(c['component_type_code'] for c in components)=={'pulse_engine':15,'warp_engine':18,'veltrio_tank':5,'astralio_tank':5,'storage':5,'mineral_extractor':5,'gas_extractor':5,'weapon':15,'shield_generator':15,'armor':5}, 'Type counts')
    require(len({c['name'] for c in components})==93, 'Component names')
    require(len(comp['starter_components'])==10, 'Starter slots')
    starter=[codes[c] for c in comp['starter_components'].values()]
    require(all(c['tier']==1 and c['initial_equipment'] for c in starter), 'Starter tier')
    require(sum(int(c['base_price']) for c in starter)==22000, 'Starter price')
    require(sum(c['cargo_units'] for c in starter)==158, 'Starter cargo')
    require(sum(n['difficulty_weight'] for n in nul)==100, 'Nul weights')
    cls={p['class_code']:p for p in ship['class_profiles']}
    makers={p['race_code']:p for p in ship['manufacturer_adjustments']}
    nonstarter=[]
    for m in models:
        p=cls[m['class_code']]
        require(m['base_price']==p['base_price'] and m['max_hull']==p['max_hull'], 'Price/hull mismatch')
        for k in attrs:
            factor=F(1) if m['class_code']=='multipurpose' else F(makers[m['manufacturer_race_code']].get(k,'1'))
            v=F(m[k]); require(v>0 and v==F(p[k])*factor, 'Model factor mismatch'); scaled(v,MICRO)
        if m['class_code']=='multipurpose': require(all(F(m[k])==1 for k in attrs),'Starter model neutrality')
        else: nonstarter.append(tuple(F(m[k]) for k in attrs)+(F(m['max_hull']),))
    require(len(set(nonstarter))==30, 'Nonstarter model differentiation')
    type_map={t['code']:t for t in comp['types']}
    for c in components:
        t=type_map[c['component_type_code']]
        require(int(c['base_price'])==int(t['base_price_tier_I'])*comp['price_multipliers'][c['tier']-1], 'Price multiplier')
        require(c['cargo_units']==t['cargo_units'], 'Cargo occupancy')
        if 'speed' in c['stats']:
            for k in ('speed','fuel_consumption'):
                x=F(c['stats'][k]);require(x>0,'Positive propulsion');scaled(x,NANO)
            n=c['stats']['max_jump_connections']
            require(n is None if c['component_type_code']=='pulse_engine' else 1<=n<=3, 'Jump count')
    # Cross-check source bounds and reference moons against published source when available.
    source=DOCS/'technical/universe-generation/validation/balance/balance-results.json'
    homes=DOCS/'technical/universe-generation/homeworlds'
    if source.is_file():
        published={s['system']:s for s in read(source)['systems']}
        for n in nav['systems']:
            old=published[n['system']]
            for k in ('outer_round_trip_upper_bound_au','entry_distance_max_au'):
                require(F(n[k])==F(old[k]), 'Source distance differs')
            service=next(s for s in old['services'] if s['type']=='supply')
            require(service['body']==n['moon'] and F(service['one_way_upper_bound_au'])==F(n['moon_radius_au']), 'Source moon differs')
            homefile=homes/(n['system'].lower()+'.json')
            if homefile.is_file():
                j=read(homefile); moon=next(b for b in j['bodies'] if b['name']==n['moon']); require(moon['parent_code']==j['homeworld_code'] and F(moon['orbital_radius_au'])==F(n['moon_radius_au']) and bool(moon['resources']), 'Homeworld moon mismatch')
    # Use independent exact arithmetic on the current catalog; no simulated orbit engine.
    results=[]; combos=[]; combat=[]; travels=[]
    for n in nav['systems']:
        r=n['race']; m=next(m for m in models if m['class_code']=='multipurpose' and m['manufacturer_race_code']==r)
        p=codes['pulse-balanced-01']['stats']; w=codes['warp-balanced-01']['stats']
        cv=effective(m,r,'pulse_consumption_multiplier',p['fuel_consumption']); ca=effective(m,r,'warp_consumption_multiplier',w['fuel_consumption'])
        vp=effective(m,r,'pulse_speed_multiplier',p['speed']); va=effective(m,r,'warp_speed_multiplier',w['speed'])
        margin=F(1,NANO)
        outer=2*fuel(F(n['outer_round_trip_upper_bound_au'])/2+margin,cv)
        entry=fuel(F(n['entry_distance_max_au'])+margin,cv)
        moon=2*fuel(F(n['moon_radius_au'])+margin,cv)
        hyper=2*fuel(F(30),ca)
        require(outer<=120*MICRO and entry<=120*MICRO and hyper<=80*MICRO,'Initial autonomy')
        require(moon<=12*MICRO,'Solar covers moon route')
        results.append(dict(race=r,system=n['system'],outer_round_trip_veltrio_micro=outer,entry_return_veltrio_micro=entry,moon_round_trip_veltrio_micro=moon,round_trip_60ly_astralio_micro=hyper,outer_plus_entry_deficit_micro=max(0,outer+entry-120*MICRO),emergency_local_price=min(500,ceil(F(5*moon,MICRO))),emergency_round_trip_price=min(500,ceil(F(5*entry+20*hyper,MICRO)))))
        travels.append(dict(race=r,internal_10au_duration_ms=duration(F(10),vp),internal_10au_fuel_micro=fuel(F(10),cv),interstellar_30ly_duration_ms=duration(F(30),va),interstellar_30ly_fuel_micro=fuel(F(30),ca)))
        enemy=nul[0]; pv=vp/F('0.2'); ev=F(enemy['relative_pulse_speed'])
        for player_first in ([False,True] if pv==ev else [pv>ev]):
            player=dict(attack=effective(m,r,'attack_multiplier',120),shield=effective(m,r,'shield_multiplier',500),hull=F(m['max_hull']),armor=min(F('.75'),effective(m,r,'armor_multiplier',F('.15'))),fs=F(1),fc=F(1))
            foe=dict(attack=F(enemy['base_attack']),shield=F(enemy['max_shield']),hull=F(enemy['max_hull']),armor=F(enemy['armor_pct'])/100,fs=F(enemy['shield_damage_factor']),fc=F(enemy['hull_damage_factor']))
            for turn in range(1,41):
                a,b=(player,foe) if (turn%2==1)==player_first else (foe,player);strike(a,b)
                if b['hull']==0:break
            require(foe['hull']==0 and player['hull']>0, 'Specter initial victory')
            combat.append(dict(race=r,player_first=player_first,turns=turn,duration_ms=turn*3000,hull_remaining=text(player['hull']),shield_remaining=text(player['shield'])))
        for model in models:
            for c in components:
                if c['component_type_code'] not in ('pulse_engine','warp_engine'):continue
                k='pulse' if c['component_type_code']=='pulse_engine' else 'warp'
                v=effective(model,r,k+'_speed_multiplier',c['stats']['speed']); x=effective(model,r,k+'_consumption_multiplier',c['stats']['fuel_consumption']);scaled(v,NANO);scaled(x,NANO)
                combos.append((k,x,v))
    max_p=max(x for k,x,v in combos if k=='pulse');max_w=max(x for k,x,v in combos if k=='warp')
    require(max_p==F('2.39085') and max_w==F('1.452'),'Maximum consumption')
    # Boundaries: explicit minimum fuel, exact affordable amount, one micro short, solar threshold.
    require(fuel(F(0),F(1))==1 and duration(F(0),F(1))==1000,'Minima')
    req=fuel(F(10),F('1.65'));require(req==16500000 and not req-1>=req,'Fuel boundary')
    require(12*10==120 and (12*MICRO-1)*10<120*MICRO,'Solar boundary')
    require(galactic_distance(30,0)==30 and galactic_distance(20,20)==F('28.284271247'),'Galactic distance')
    require(len(combat)==7 and len(combos)==36*6*33,'Combination count')
    return dict(scope='R01.1–3 exact rational design reference; no DB, production code, live orbit simulation or economic liveness proof',counts=dict(playable_models=36,nul_models=5,component_models=93,racial_modifiers=16,recognized_modifier_codes=12,propulsion_combinations=len(combos),specter_scenarios=len(combat)),navigation=results,travel_examples=travels,specter=combat,maxima=dict(veltrio_per_au=text(max_p,NANO),astralio_per_ly=text(max_w,NANO),sol_entry_max_veltrio_micro=fuel(F('31.559')+F(1,NANO),max_p),max_30ly_astralio_micro=fuel(F(30),max_w),max_60ly_round_trip_astralio_micro=2*fuel(F(30),max_w)))


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true',help='Compare with the frozen reference results without writing'); args=parser.parse_args()
    result=json.dumps(run(),ensure_ascii=False,indent=2)+'\n'
    if args.check:
        require((HERE/'results.json').read_text(encoding='utf-8')==result,'Reference result differs'); print('OK: R01.1–3 reference results match; no files modified.')
    else: sys.stdout.write(result)

if __name__=='__main__':main()
