"""Independent exact reference, not game code. Prices/durations from T05.8D."""
from fractions import Fraction as F
from pathlib import Path
from math import floor, ceil
import json
from functools import lru_cache

ROOT=Path(__file__).parent
GASES={'oxygen','nitrogen','methane','hydrogen'}
@lru_cache(maxsize=None)
def expected_actions(capacity, outcomes):
    # E[0]=0; E[n]=1+mean(E[max(0,n-q)]). All q positive.
    e=[F(0)]
    for n in range(1,capacity+1):
        e.append(1+sum(e[max(0,n-q)] for q in outcomes)/len(outcomes))
    return e[-1]

def rounded(v):
    # Presentation only; computations above use exact rational numbers.
    return round(float(v),6)

def extraction(resource,race,capacity,tier=1,overhead=0):
    code,price,seconds,mean=resource
    lo,hi={30:(20,40),22.5:(15,30)}[mean]
    racial=F(11,10) if (race=='nexari' and code not in GASES) or (race=='aqualis' and code in GASES) else F(1)
    mult=racial*(F(5,4) if tier==2 else F(1))
    outcomes=tuple(max(1,floor(q*mult)) for q in range(lo,hi+1))
    actions=expected_actions(capacity,outcomes)
    t=actions*(seconds+overhead)+overhead
    return {'resource':code,'cargo':capacity,'price':price,'seconds':rounded(t),'actions':rounded(actions),'revenue':capacity*price,'credits_per_minute':rounded(F(capacity*price*60)/t)}

def main():
    inputs=json.loads((ROOT/'economy-inputs.json').read_text())
    result=[]
    for s in inputs['systems']:
        race=s['race'];cap=90 if race=='elyth' else 100
        def best(c,t=1,o=0):
            return max((extraction(r,race,c,t,o) for r in s['resources']),key=lambda r:r['credits_per_minute'])
        base=best(cap); pct=F(s['trade_pct'],100)
        buy_factor=F(6,5)*(1-pct)
        costs={str(p):ceil(p*buy_factor) for p in (50000,120000,180000,300000,400000)}
        extractor=ceil(6000*F(105,100)*buy_factor)
        r={'race':race,'system':s['system'],'base':base,'interaction_15s':best(cap,o=15),'extractor_II':best(cap,t=2),'storage_II':best(cap*2),'extractor_purchase':extractor,'ship_prices':costs,'second_exploration_hours':round((costs['120000']+10000-5000)/base['credits_per_minute']/60,6),'workshop_round_trip_fuel_purchase_units':ceil(F(s['workshop_au'])*2*F(3,2)*F(s['fuel_multiplier']))}
        result.append(r)
    hangars=[{'from_level':i+1,'materials':sum(m),'capacity':inputs['hangar_capacity'][i]} for i,m in enumerate(inputs['hangar_materials'])]
    assert all(x['materials']<=x['capacity'] for x in hangars)
    # No profitable identical-coefficient ordinary NPC round trip for M in [-15%,15%].
    checks=0
    for p in range(1,501):
        for m in range(-15,16):
            M=F(m,100)
            for c in (F(4,5),F(1),F(6,5)):
                assert ceil(p*c*F(6,5)*(1-M))>=floor(p*c*F(4,5)*(1+M));checks+=1
    assert floor(F(30)*F(5,2)*F(162,100)*F(11,10))==133
    return {'systems':result,'hangars':hangars,'hangar_total':sum(inputs['hangar_cost']),'npc_round_trip_checks':checks}
if __name__=='__main__':print(json.dumps(main(),sort_keys=True,ensure_ascii=False,indent=2))
