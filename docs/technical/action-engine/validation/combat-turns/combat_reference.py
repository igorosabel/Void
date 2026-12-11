#!/usr/bin/env python3
"""T06.7B: reference calculations, not production code or balance certification."""
from dataclasses import dataclass
from fractions import Fraction as F
import json
from pathlib import Path

SCALE = 10**6

def fraction(x):
    return F(str(x))

def half_up(x):
    assert x >= 0
    return (2*x.numerator + x.denominator)//(2*x.denominator)

def ceil(x):
    return -(-x.numerator//x.denominator)

def micro(x):
    return half_up(fraction(x)*SCALE)

def damage(attack, shield, hull, fs, fc, armor):
    """attack/shield/hull: integer micro-points. Factors: exact rationals."""
    fs,fc,armor=map(fraction,(fs,fc,armor))
    assert min(attack,shield,hull)>=0 and fs>0 and fc>0 and 0<=armor<=F(3,4)
    absorbed=min(F(shield),attack*fs)
    remaining=max(F(0),attack-absorbed/fs)
    sd=min(shield,half_up(absorbed))
    hd=0 if remaining==0 else min(hull,half_up(max(F(SCALE),remaining*fc*(1-armor))))
    return sd,hd,shield-sd,hull-hd

def flee_duration(v):
    v=fraction(v)
    assert v>0
    return ceil(max(F(10),min(F(40),20/v))*1000)

def flee_cost(capacity_i, consumption_multiplier):
    """Illustrative exact factor; real equipment catalog not fixed."""
    assert fraction(capacity_i)>0 and fraction(consumption_multiplier)>0
    return ceil(fraction(capacity_i)*fraction(consumption_multiplier)*SCALE/20)

@dataclass
class Ship:
    attack:int=micro(120)
    shield:int=micro(500)
    hull:int=micro(500)
    max_hull:int=micro(500)
    fs:str='1'
    fc:str='1'
    armor:str='0.15'
    speed:str='1'
    fuel:int=micro(30)
    cost:int=micro(5)
    mode:str='never'
    threshold:int=50
    flee_end:int|None=None
    suppressed:bool=False
    spent:int=0
    can_flee:bool=True

class Combat:
    def __init__(self,a,b,initiative=0):
        self.ships=[a,b]; self.initiative=initiative; self.turn=0; self.now=0
        self.result=None; self.ended_at=None; self.events=[]; self.turns=[]
        self.auto(0)
    def start(self,i,t,manual=True):
        s=self.ships[i]
        if self.result or not s.can_flee or s.flee_end is not None or s.hull<=0 or s.fuel<s.cost:return False
        s.flee_end=t+flee_duration(s.speed)
        self.events.append((t,'flee_started',i,'manual' if manual else 'auto'))
        return True
    def cancel(self,i,t):
        s=self.ships[i]
        if self.result or s.flee_end is None or t>=s.flee_end:return False
        s.flee_end=None;s.suppressed=True;self.events.append((t,'flee_cancelled',i));return True
    def auto(self,t):
        if self.result:return
        for i,s in enumerate(self.ships):
            if s.suppressed:continue
            if s.mode=='immediate' or (s.mode=='shield_empty' and s.shield==0) or (s.mode=='hull_threshold' and s.hull*100<=s.max_hull*s.threshold):self.start(i,t,False)
    def finish(self,t,result,escaped=()):
        assert self.result is None
        self.result=result;self.ended_at=t
        for i,s in enumerate(self.ships):
            if s.flee_end is not None:
                if i in escaped:
                    s.fuel-=s.cost;s.spent+=s.cost;self.events.append((t,'flee_completed',i))
                else:self.events.append((t,'flee_cancelled' if result=='timeout' else 'flee_interrupted',i,result))
                s.flee_end=None
        self.events.append((t,'finished',result))
    def advance(self,until):
        assert until>=self.now
        while not self.result:
            turn_at=(self.turn+1)*3000
            t=min([turn_at,120000]+[s.flee_end for s in self.ships if s.flee_end is not None])
            if t>until:break
            self.now=t
            if t==turn_at and self.turn<40:
                i=(self.initiative+self.turn)%2;a,b=self.ships[i],self.ships[1-i]; self.turn+=1
                if a.flee_end is not None:
                    self.turns.append((self.turn,t,i,'skipped_flee',0,0))
                else:
                    sd,hd,b.shield,b.hull=damage(a.attack,b.shield,b.hull,a.fs,a.fc,b.armor)
                    self.turns.append((self.turn,t,i,'executed',sd,hd))
                    if b.hull==0:self.finish(t,f'defeat_{1-i}');break
            escaping=tuple(i for i,s in enumerate(self.ships) if s.flee_end==t)
            if escaping:self.finish(t,'mutual_flee' if len(escaping)==2 else f'flee_{escaping[0]}',escaping);break
            if t==120000:self.finish(t,'timeout');break
            self.auto(t)
        self.now=until
    def command(self,t,kind,i):
        self.advance(t) # scheduled events at t precede the manual command
        return self.start(i,t) if kind=='start' else self.cancel(i,t)


def tests():
    names=[]
    def check(name,condition):
        assert condition,name
        names.append(name)
    check('rapid_partial_shield',damage(micro(120),micro(72),micro(500),'1.2','.9','.25')==(micro(72),micro('40.5'),0,micro('459.5')))
    check('exact_shield_absorption',damage(micro(120),micro(144),micro(500),'1.2','.9','.25')==(micro(144),0,0,micro(500)))
    check('heavy_no_shield',damage(micro(120),0,micro(500),'.9','1.2','.25')[1]==micro(108))
    check('minimum_hull_damage',damage(1,0,micro(500),'1','1','.75')[1]==SCALE)
    check('minimum_capped_by_hull',damage(1,0,1,'1','1','.75')[1]==1)
    check('zero_attack',damage(0,micro(10),micro(10),'1','1','0')==(0,0,micro(10),micro(10)))
    check('half_up_micro',damage(1,10,10,'1.5','1','0')[0]==2)
    check('duration_bounds',[flee_duration(v) for v in ['.25','1','1.2','3']]==[40000,20000,16667,10000])
    check('fuel_ceiling',flee_cost('100','1.0000001')==5000001)
    c=Combat(Ship(shield=0,hull=micro(1)),Ship(shield=0),initiative=1);c.advance(120000)
    check('defeat_no_counterattack',c.result=='defeat_0' and c.turn==1 and c.ended_at==3000)
    c=Combat(Ship(attack=0),Ship(attack=0));c.advance(120000)
    check('timeout_40_turns',c.result=='timeout' and c.turn==40)
    c=Combat(Ship(attack=0,mode='immediate'),Ship(attack=0));c.advance(20000)
    check('initial_auto_flee',c.result=='flee_0' and c.ships[0].spent==micro(5) and all(t[3]=='skipped_flee' for t in c.turns if t[2]==0))
    c=Combat(Ship(attack=0,mode='immediate',fuel=0),Ship(attack=0));c.advance(3000)
    check('insufficient_fuel_attacks',c.turns[0][3]=='executed' and c.ships[0].flee_end is None)
    c=Combat(Ship(attack=0,mode='immediate'),Ship(attack=0));c.command(5000,'cancel',0);c.advance(30000)
    check('cancel_suppresses_auto',c.ships[0].flee_end is None and c.ships[0].spent==0 and c.turns[2][3]=='executed')
    check('manual_restart_after_cancel',c.command(31000,'start',0))
    c.advance(51000);check('manual_restart_consumes_once',c.result=='flee_0' and c.ships[0].spent==micro(5))
    c=Combat(Ship(attack=0,mode='immediate'),Ship(attack=0,mode='immediate'));c.advance(20000)
    check('mutual_flee',c.result=='mutual_flee' and all(s.spent==micro(5) for s in c.ships))
    c=Combat(Ship(attack=0,mode='immediate'),Ship(attack=0,speed='1.5',mode='immediate'));c.advance(20000)
    check('earlier_flee_interrupts_other',c.result=='flee_1' and c.ships[0].spent==0 and c.ships[1].spent==micro(5))
    # Exact-coincidence lethal case, no earlier lethal turn.
    c=Combat(Ship(attack=0,shield=0,hull=micro(340),armor='0',speed='2'),Ship(attack=micro(120)),initiative=0);c.command(8000,'start',0);c.advance(18000)
    check('lethal_impact_precedes_flee',c.result=='defeat_0' and c.ended_at==18000 and c.ships[0].spent==0)
    c=Combat(Ship(attack=0,speed='2',shield=0,hull=micro(1000)),Ship(attack=micro(120)),initiative=0);c.command(8000,'start',0);c.advance(18000)
    check('nonlethal_impact_precedes_flee',c.result=='flee_0' and c.turn==6 and c.ships[0].spent==micro(5))
    c=Combat(Ship(attack=0,speed='2'),Ship(attack=0));c.command(110000,'start',0);c.advance(120000)
    check('flee_at_limit',c.result=='flee_0' and c.turn==40)
    c=Combat(Ship(attack=0,speed='2'),Ship(attack=0));c.command(111000,'start',0);c.advance(120000)
    check('incomplete_flee_at_limit',c.result=='timeout' and c.ships[0].spent==0)
    c=Combat(Ship(attack=0,speed='2'),Ship(attack=0));c.command(1000,'start',0)
    check('cancel_at_completion_rejected',not c.command(11000,'cancel',0) and c.result=='flee_0')
    c=Combat(Ship(attack=0),Ship(attack=0));c.command(3000,'start',0)
    check('manual_command_at_turn_after_attack',c.turns[0][3]=='executed')
    c=Combat(Ship(attack=0,mode='immediate'),Ship(attack=0,can_flee=False,mode='immediate'));c.advance(20000)
    check('nul_never_flees',c.result=='flee_0' and c.ships[1].spent==0)
    c=Combat(Ship(attack=0,shield=micro(100),mode='shield_empty'),Ship(attack=micro(120)),initiative=1);c.advance(3000)
    check('auto_shield_threshold_after_impact',c.ships[0].flee_end==23000 and c.ships[0].shield==0)
    c=Combat(Ship(attack=0,shield=0,hull=micro(260),max_hull=micro(500),mode='hull_threshold',threshold=50),Ship(attack=micro(120)),initiative=1);c.advance(3000)
    check('auto_hull_threshold_after_impact',c.ships[0].flee_end==23000 and c.ships[0].hull<=micro(250))
    c=Combat(Ship(attack=0),Ship(attack=0,speed='2'));c.command(2000,'start',1);c.advance(12000)
    check('own_turn_at_flee_completion_skipped',c.result=='flee_1' and c.turns[-1][3]=='skipped_flee')
    c=Combat(Ship(attack=0,speed='2'),Ship(attack=0));c.command(1000,'start',0);c.command(3000,'cancel',0)
    check('cancel_at_own_turn_no_extra_attack',c.turns[0][3]=='skipped_flee' and c.ships[0].spent==0)
    a=Combat(Ship(),Ship());b=Combat(Ship(),Ship());a.advance(120000)
    for t in range(3000,120001,3000):b.advance(t)
    check('catchup_matches_on_time',a.turns==b.turns and a.result==b.result and a.ended_at==b.ended_at)
    # deterministic exhaustive grid of reference numeric inputs
    cases=0
    for a in [0,1,500001,120*SCALE,540*SCALE]:
        for s in [0,1,500000,72*SCALE,144*SCALE,500*SCALE,2990*SCALE]:
            for h in [1,999999,500*SCALE,3000*SCALE]:
                for fs,fc in [('1','1'),('1.2','.9'),('.9','1.2')]:
                    for armor in ['0','.15','.25','.75']:
                        sd,hd,sa,ha=damage(a,s,h,fs,fc,armor)
                        assert 0<=sd<=s and 0<=hd<=h and sa+sd==s and ha+hd==h
                        if F(s)>=a*F(fs):assert hd==0
                        if hd:assert hd>=min(h,SCALE)
                        cases+=1
    return {'status':'ok','named_checks':len(names),'checks':names,'damage_grid_cases':cases,'limitations':['In-memory reference model, not PHP or MariaDB','Hypothetical fuel and ship values','No PvP/Nul economic consequences, presence, leases or database concurrency','Initiative slot supplied explicitly; production RNG contract pending']}

if __name__=='__main__':
    results=tests();print(json.dumps(results,indent=2,ensure_ascii=False))
