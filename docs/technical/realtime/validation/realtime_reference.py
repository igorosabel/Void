#!/usr/bin/env python3
"""Deterministic design reference, not production WebSocket/SQL code."""
import itertools
import json
from dataclasses import dataclass
from pathlib import Path

checks = []
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

@dataclass(frozen=True)
class Connection:
    rest: int
    ws: int
    session: int = 100
    service: int = 100
    epoch: int = 1
    confirmed: bool = True
    closed: bool = False
    def valid(self, now, epoch=1):
        return self.confirmed and not self.closed and self.epoch == epoch and now < min(self.rest, self.ws, self.session, self.service)

# Compare the min/max projection with the direct conjunction/disjunction.
count = 0
for deadlines in itertools.product((0, 1, 2, 3), repeat=6):
    a = Connection(*deadlines[:2], service=deadlines[2])
    b = Connection(*deadlines[3:5], service=deadlines[5])
    for t in range(4):
        direct = any(t < c.rest and t < c.ws and t < c.session and t < c.service for c in (a,b))
        projected = t < max(min(c.rest,c.ws,c.session,c.service) for c in (a,b))
        assert direct == projected == (a.valid(t) or b.valid(t))
        count += 1
check('presence_min_max_exhaustive', count == 16384)
check('no_cross_instance_transport', not any(c.valid(5) for c in (Connection(10,0),Connection(0,10))))
check('expiry_exclusive', not Connection(45,45).valid(45))
check('unconfirmed_socket_not_present', not Connection(45,45,confirmed=False).valid(1))
check('closed_socket_not_present', not Connection(45,45,closed=True).valid(1))
check('old_epoch_not_present', not Connection(45,45).valid(1,2))
check('expired_session_not_present', not Connection(45,45,session=3).valid(3))
check('expired_service_not_present', not Connection(45,45,service=3).valid(3))
check('one_device_survives', Connection(45,45).valid(10) or Connection(45,45,closed=True).valid(10))

def renew(c,t,transport):
    if not c.valid(t): return None
    return Connection(t+45 if transport=='rest' else c.rest,t+45 if transport=='ws' else c.ws,c.session,c.service,c.epoch)
check('late_heartbeat_cannot_revive', renew(Connection(45,45),45,'ws') is None)
check('renewal_only_own_transport', renew(Connection(45,45),15,'ws') == Connection(45,60))

# Responses are accepted only for an outstanding request on its own generation/action.
class Pending:
    def __init__(self): self.items={}; self.done=[]
    def send(self,g,r,a): self.items[(g,r)]=a
    def receive(self,g,r,a):
        if self.items.get((g,r)) != a: return False
        del self.items[(g,r)]; self.done.append(r); return True
    def close(self,g): self.items={k:v for k,v in self.items.items() if k[0]!=g}
for order in itertools.permutations(('a','b','c')):
    p=Pending()
    for r in order: p.send(1,r,'heartbeat')
    for r in reversed(order): assert p.receive(1,r,'heartbeat')
    assert not p.items and p.done==list(reversed(order))
check('response_permutations', True)
p=Pending(); p.send(1,'a','sync')
check('wrong_action_does_not_consume', not p.receive(1,'a','heartbeat') and len(p.items)==1)
check('wrong_generation_does_not_consume', not p.receive(2,'a','sync') and len(p.items)==1)
p.close(1); p.send(2,'b','sync')
check('late_response_after_close', not p.receive(1,'a','sync') and p.receive(2,'b','sync'))
check('duplicate_response_discarded', not p.receive(2,'b','sync'))

# Absolute snapshots, including duplicates and > JS safe integer revisions.
updates=[('9007199254740992','20'),('9007199254740993','30'),('9007199254740994','40'),('9007199254740993','30'),('9007199254740991','10')]
n=0
for perm in itertools.permutations(updates):
    state=('0','0')
    for item in perm:
        if int(item[0])>int(state[0]): state=item
    assert state==('9007199254740994','40'); n+=1
check('absolute_snapshot_permutations', n==120)

class Dirty:
    def __init__(self): self.generation=0; self.covered=0; self.inflight=None
    def invalidate(self): self.generation+=1
    def start(self):
        assert self.inflight is None; self.inflight=self.generation
    def finish(self,success=True):
        if success: self.covered=max(self.covered,self.inflight)
        self.inflight=None
    @property
    def dirty(self): return self.covered<self.generation
x=Dirty();x.invalidate();x.start();x.invalidate();x.finish()
check('invalidation_during_query',x.dirty)
x.start();x.finish(False);check('failure_keeps_dirty',x.dirty)
x.start();x.finish();check('second_query_covers_invalidation',not x.dirty)

# Outbox claim fencing; attempt budget counts every actual claim incl uncertain crash.
@dataclass
class Target:
    event_id: str='00000000-0000-4000-8000-000000000001'
    status: str='pending'
    attempt_count:int=0
    available:int=0
    expiry:int=300
    token:str|None=None
    lease:int=0
    def claim(self,now,token):
        if self.status!='pending' or now<self.available: return False
        if now>=self.expiry: self.status='expired';return False
        self.attempt_count+=1;self.status='processing';self.token=token;self.lease=now+30;return True
    def finish(self,now,token,result):
        if self.status!='processing' or self.token!=token or now>=self.lease: return False
        self.token=None
        if result=='done':self.status='dispatched'
        elif now>=self.expiry:self.status='expired'
        elif self.attempt_count>=6:self.status='requires_review'
        else:self.status='pending';self.available=now+2**(self.attempt_count-1)
        return True
    def recover(self,now):
        if self.status!='processing' or now<self.lease:return False
        self.token=None
        if now>=self.expiry:self.status='expired'
        elif self.attempt_count>=6:self.status='requires_review'
        else:self.status='pending';self.available=now+2**(self.attempt_count-1)
        return True
x=Target(); check('claim_once',x.claim(0,'a') and not x.claim(0,'b'))
check('lease_boundary',not x.finish(30,'a','done') and x.recover(30))
check('recover_and_fence',x.claim(31,'b') and not x.finish(32,'a','done'))
check('retry_preserves_event_identity',x.event_id=='00000000-0000-4000-8000-000000000001' and x.finish(32,'b','done'))
x=Target(); t=0; delays=[]
for i in range(6):
    assert x.claim(t,str(i));assert x.finish(t,str(i),'failure')
    if i<5:delays.append(x.available-t);t=x.available
check('six_attempt_budget',x.attempt_count==6 and x.status=='requires_review' and delays==[1,2,4,8,16])
x=Target(expiry=5);check('expired_before_claim',not x.claim(5,'a') and x.status=='expired')
x=Target();x.claim(0,'a');check('empty_audience_terminal',x.finish(1,'a','done') and x.status=='dispatched')

# Domain cursor differs from live turn number; REST may skip private sequences.
rest_cursor=2;last_turn=2;buffer={4:'turn4'}
check('turn_gap_detected',4>last_turn+1)
rest_page=[(4,3),(6,4)] # missing seq 3,5 are not visible in this projection
for sequence,turn in rest_page:
    assert turn==last_turn+1;last_turn=turn
rest_cursor=6;buffer.pop(4)
check('rest_cursor_advances_over_filtered_history',rest_cursor==6 and last_turn==4 and not buffer)
check('sequence_gap_not_turn_gap',8>rest_cursor+1 and 5==last_turn+1)

# Projection policy example: own/friend audience has different visibility.
def presence_payload(own,friend):
    if own:return {'playerId':48,'connected':True,'connectionEpoch':'7'}
    if friend:return {'playerId':48,'connected':True}
    return None
check('friend_cannot_see_epoch', 'connectionEpoch' not in presence_payload(False,True))
check('former_friend_omitted',presence_payload(False,False) is None)
check('own_presence_projection',presence_payload(True,False)['connectionEpoch']=='7')

result={'reference':'T07.10-v1','named_checks':len(checks),'presence_cases':count,'snapshot_permutations':n,'correlation_permutations':6,'retry_delays_seconds':delays,'checks':checks,'limitations':'Pure Python reference only; no SQL, browser, network, real plugin or generated client.'}
print(json.dumps(result,indent=2,ensure_ascii=False))
