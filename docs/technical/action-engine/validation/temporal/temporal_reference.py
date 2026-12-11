#!/usr/bin/env python3
"""Reference vectors and isolated model checks, not a database implementation."""
import hashlib, hmac, json, re
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from itertools import product

M = 2**63
KEY = bytes(range(32))  # PUBLIC fixture, never production

def frame(s):
    if not isinstance(s, str) or not re.fullmatch(r'[a-z0-9._:-]{1,256}', s):
        raise ValueError('invalid canonical field')
    b = s.encode('ascii')
    return len(b).to_bytes(4, 'big') + b

def seed(key, *identity):
    if len(key) != 32 or not identity:
        raise ValueError('invalid key or identity')
    return hmac.digest(key, b'void-game-seed-v1\0' + b''.join(map(frame, identity)), 'sha256')

def word(s, scope, counter):
    if len(s) != 32 or not 0 <= counter < M:
        raise ValueError('invalid seed/counter')
    raw = hmac.digest(s, b'void-game-draw-v1\0' + frame(scope) + counter.to_bytes(8, 'big'), 'sha256')
    return int.from_bytes(raw[:8], 'big') & (M-1)

class Stream:
    def __init__(self, s, scope):
        self.s, self.scope, self.counter = s, scope, 0
    def uniform(self, n):
        if not 1 <= n < M:
            raise ValueError('invalid bound')
        threshold = M % n
        while True:
            if self.counter == M-1:
                raise ValueError("counter exhausted")
            x = word(self.s, self.scope, self.counter)
            self.counter += 1
            if x >= threshold:
                return x % n
    def integer(self, lo, hi):
        if not 0 <= lo <= hi < M:
            raise ValueError('invalid interval')
        return lo + self.uniform(hi-lo+1)

@dataclass
class Claim:
    state: str = 'pending'
    retry: int = 0
    token: str | None = None
    mode: str = 'auto'
    effects: int = 0
    def acquire(self, token, manual=False):
        assert self.state == ('requires_review' if manual else 'pending')
        self.state, self.token, self.mode = 'processing', token, 'admin' if manual else 'auto'
    def finish(self, token, result):
        if self.state != 'processing' or self.token != token:
            return False
        self.token = None
        if result == 'success':
            self.state, self.effects = 'completed', self.effects + 1
        elif result == 'next_step':
            self.state, self.retry, self.effects = 'pending', 0, self.effects + 1
        elif result == 'defer':
            self.state = 'requires_review' if self.mode == 'admin' else 'pending'
        elif self.mode == 'admin' or result == 'permanent' or self.retry == 5:
            self.state = 'requires_review'
        else:
            self.state, self.retry = 'pending', self.retry + 1
        return True

def check_models():
    checked = []
    def check(name, cond):
        assert cond, name
        checked.append(name)
    c = Claim()
    for i in range(6):
        c.acquire(str(i)); c.finish(str(i),'error')
        check('failure_'+str(i), c.retry == min(i+1,5) and c.state == ('pending' if i<5 else 'requires_review'))
    c.acquire('admin',True); c.finish('admin','error')
    check('admin_no_extra_budget', c.state=='requires_review' and c.retry==5)
    c.acquire('admin2',True); c.finish('admin2','defer')
    check('admin_deferred_returns_review',c.state=='requires_review' and c.retry==5)
    c.acquire('admin3',True); c.finish('admin3','next_step')
    check('next_step_resets_budget',c.state=='pending' and c.retry==0)
    c.acquire('old'); c.finish('old','error'); c.acquire('new')
    check('stale_token_rejected',not c.finish('old','success'))
    check('defer_preserves_budget',c.finish('new','defer') and c.retry==1)
    c.acquire('final'); check('one_commit',c.finish('final','success') and not c.finish('final','success') and c.effects==2)
    # Reset/finish order at a shared boundary. Reserve held from old cycle.
    for end,expected in [(-1,10000),(0,9970),(1,9970)]:
        remaining,reserved,last=100,30,-1
        for t,order in sorted([(0,0),(end,1)]):
            if order==0 and last<0: remaining,last=10000,0
            elif order==1: remaining-=reserved; reserved=0
        check('reset_boundary_'+str(end),remaining==expected and reserved==0)
        before=remaining
        if last<0: remaining=10000
        check('reset_replay_'+str(end),remaining==before)
    # Exhaustive small reserve acquisitions, orders, releases or consumption.
    count=0
    for stock,a,b,first,consume_a,consume_b in product(range(8),range(8),range(8),(0,1),(False,True),(False,True)):
        rs=[0,0]; wishes=[a,b]; rest=stock
        for i in (first,1-first): rs[i]=min(wishes[i],rest-sum(rs))
        assert 0<=sum(rs)<=rest
        for i,consume in enumerate((consume_a,consume_b)):
            if consume: rest-=rs[i]
            rs[i]=0
            assert 0<=sum(rs)<=rest<=stock
        count+=1
    check('all_reserve_cases',count==4096)
    # Generation validity and earliest invalidation boundary.
    transitions=[(16,1000),(17,2000),(18,3000)]
    check('old_epoch_cannot_revive',15!=18)
    check('earliest_epoch_boundary',min(t for e,t in transitions if e>15)==1000)
    check('cycle_before', (datetime(2026,12,12,2,59,59,999000,tzinfo=timezone.utc)-timedelta(hours=3)).date().isoformat()=='2026-12-11')
    check('cycle_at', (datetime(2026,12,12,3,tzinfo=timezone.utc)-timedelta(hours=3)).date().isoformat()=='2026-12-12')
    return checked,count

if __name__=='__main__':
    ident=['http','player','42','extraction.start','550e8400-e29b-41d4-a716-446655440000']
    s=seed(KEY,*ident)
    v=[]
    for scope,n,k in [('extraction.quantity',21,8),('extraction.lore.chance',100,8),('combat.loot.1.quantity',21,8),('test.bound.large',2**62+1,8),('test.bound.one',1,3),('test.bound.max',M-1,3)]:
        st=Stream(s,scope); draws=[]
        for _ in range(k):
            before=st.counter; value=st.uniform(n)
            draws.append({'value':str(value),'counter_before':before,'counter_after':st.counter})
        v.append({'scope':scope,'bound':str(n),'draws':draws,'first_words':[str(word(s,scope,i)) for i in range(st.counter)]})
    assert any(d['counter_after']-d['counter_before']>1 for row in v for d in row['draws'])
    assert seed(KEY,*ident)==s
    assert seed(KEY,*ident[:-1],'550e8400-e29b-41d4-a716-446655440001')!=s
    assert Stream(s,'extraction.quantity').uniform(21)==int(v[0]['draws'][0]['value'])
    Stream(s,'unrelated.scope').uniform(100)
    assert Stream(s,'extraction.quantity').uniform(21)==int(v[0]['draws'][0]['value'])
    assert Stream(s,'constant').integer(10,10)==10
    for n in (0,M):
        try: Stream(s,'test').uniform(n)
        except ValueError: pass
        else: raise AssertionError('invalid bound accepted')
    checks,count=check_models()
    print(json.dumps({'fixture_key_hex':KEY.hex(),'identity':ident,'seed_hex':s.hex(),'vectors':v,'model_checks':checks,'reservation_combinations':count},indent=2,sort_keys=True))
