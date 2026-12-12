#!/usr/bin/env python3
"""Deterministic design model, not an Angular/browser implementation."""
from dataclasses import dataclass
from itertools import product, permutations
from fractions import Fraction
from collections import deque
import json

checks = []

def check(name, condition):
    if not condition:
        raise AssertionError(name)
    checks.append(name)

@dataclass(frozen=True)
class Context:
    session: int
    connection: int
    language: int
    scope: str


def same_context(captured, current, localized=False):
    return (captured.session == current.session and
            captured.connection == current.connection and
            captured.scope == current.scope and
            (not localized or captured.language == current.language))


def can_write(session, ready, mode, fresh, authorized, incompatible, restoring, uncertain):
    return (session and ready and mode == 'normal' and fresh and authorized
            and not incompatible and not restoring and not uncertain)


def wallet_apply(state, revision, balance, detail=None):
    old_rev, old_balance, old_detail = state
    if revision < old_rev:
        return state
    if revision == old_rev:
        if balance != old_balance or (detail is not None and old_detail is not None and detail != old_detail):
            raise ValueError('incompatible same revision')
        return (revision, balance, old_detail if detail is None else detail)
    return (revision, balance, detail)


class QueryState:
    def __init__(self):
        self.dirty = 0
        self.covered = 0
        self.inflight = None
    def invalidate(self):
        self.dirty += 1
    def start(self):
        if self.inflight is not None:
            return False
        self.inflight = self.dirty
        return True
    def finish(self, success):
        if self.inflight is None:
            raise ValueError('no inflight query')
        if success:
            self.covered = self.inflight
        self.inflight = None
    @property
    def needs_refresh(self):
        return self.dirty != self.covered


def suspect_suspension(wall_delta, mono_delta):
    return mono_delta < 0 or abs(wall_delta-mono_delta)>1000


def remaining(now, end):
    return max(0, end - now)


def progress(now, start, end):
    if end is None or end <= start:
        return None
    return min(Fraction(1), max(Fraction(0), Fraction(now-start, end-start)))


def phase(now, end, terminal):
    return 'confirmed' if terminal else 'finishing' if now >= end else 'active'


def shield(now, reference_at, regeneration_start, base, maximum, rate, regenerates):
    # base is points at reference_at, not at an earlier damage instant.
    if not regenerates:
        return Fraction(base)
    return min(Fraction(maximum), base + maximum * rate * Fraction(max(0, now-max(reference_at, regeneration_start)), 60000))


def sample(t0, t1, server_ms, same_generation=True):
    rtt = t1-t0
    if not same_generation or rtt < 0 or rtt > 2000:
        return None
    return (t1, Fraction(server_ms) + Fraction(rtt, 2), rtt)


def estimate(anchor, monotonic_now):
    return anchor[1] + monotonic_now-anchor[0]


def select_sample(samples, now):
    candidates = [s for s in samples if s is not None and 0 <= now-s[0] < 60000]
    return min(candidates, key=lambda s: (s[2], -s[0])) if candidates else None


def preference_merge(base, local, remote):
    result = dict(remote)
    conflicts = []
    for key in base:
        if local[key] == base[key]:
            continue
        if remote[key] != base[key] and remote[key] != local[key]:
            conflicts.append(key)
        else:
            result[key] = local[key]
    return result, conflicts


def update_policy(compatible, ready, activity, command, dirty):
    if not compatible:
        return 'required-block'
    if not ready:
        return 'not-ready'
    if activity in {'combat', 'trade', 'nul-imminent'} or command in {'pending','uncertain'}:
        return 'defer'
    if dirty or activity in {'travel','extraction','repair','rescue'}:
        return 'confirm-with-warning'
    return 'offer'


class Log:
    LEVELS = ('debug','info','warn','error')
    CODES = {'CONNECTION_READY', 'HEARTBEAT_TIMEOUT', 'BOOTSTRAP_COMPLETED'}
    def __init__(self):
        self.entries = deque(maxlen=200)
    def append(self, code, level, duration, **untrusted):
        # Closed code vocabulary and typed metadata. No copying arbitrary objects.
        if code not in self.CODES or level not in self.LEVELS:
            return
        self.entries.append({'code':code,'level':level,'durationMs':duration if type(duration) is int and 0 <= duration <= 600000 else None})
    def show(self, minimum='debug'):
        threshold = self.LEVELS.index(minimum)
        return [dict(e) for e in self.entries if self.LEVELS.index(e['level']) >= threshold]
    def clear(self):
        self.entries.clear()


def main():
    states = list(product([False,True],[False,True],['normal','readonly','maintenance'],*[ [False,True] for _ in range(5)]))
    allowed = sum(can_write(*s) for s in states)
    check('write gate exhaustive', allowed == 1 and can_write(True,True,'normal',True,True,False,False,False))
    ctx = Context(2,7,3,'own')
    check('previous session rejected', not same_context(Context(1,7,3,'own'),ctx))
    check('previous connection rejected', not same_context(Context(2,6,3,'own'),ctx))
    check('old language localized rejected', not same_context(Context(2,7,2,'own'),ctx,True))
    check('language-neutral accepted', same_context(Context(2,7,2,'own'),ctx))
    check('different visibility rejected', not same_context(Context(2,7,3,'local'),ctx))
    rev = 9007199254740993
    updates = [(rev,100,None),(rev,100,('reserve',)),(rev+1,75,None),(rev+1,75,('new reserve',)),(rev-1,125,None)]
    orders = 0
    for order in permutations(updates):
        st = (0,0,None)
        for item in order:
            st = wallet_apply(st,*item)
        assert st == (rev+1,75,('new reserve',))
        orders += 1
    check('wallet permutations exact revision and detail', orders==120)
    check('new summary invalidates previous detail', wallet_apply((rev,100,('r',)),rev+1,75)==(rev+1,75,None))
    check('equal summary retains detail',wallet_apply((rev,100,('r',)),rev,100)==(rev,100,('r',)))
    try:
        wallet_apply((rev,100,None),rev,99)
    except ValueError:
        check('same revision conflicting content',True)
    else:
        check('same revision conflicting content',False)
    # A query may clear only the invalidation generation it captured.
    q=QueryState();q.invalidate();q.start();q.invalidate();q.finish(True)
    check('dirty during GET survives',q.needs_refresh)
    q.start();check('query single-flight',not q.start());q.finish(False)
    check('failed refresh stays dirty',q.needs_refresh)
    q.start();q.finish(True)
    check('clean when captured counter current',not q.needs_refresh)
    a=sample(1000,1120,43200000)
    check('RTT midpoint example',a[1]==43200060)
    check('monotonic advance',estimate(a,6120)==43205060)
    check('high RTT excluded',sample(0,2001,10000) is None)
    check('old connection sample excluded',sample(0,100,10000,False) is None)
    check('prefer low RTT',select_sample([a,sample(1200,1600,43200400)],2000)==a)
    check('expired sample excluded',select_sample([a],61120) is None)
    check('suspension detection example',suspect_suspension(80000,1000) and not suspect_suspension(1000,1000))
    check('deadline before',remaining(44999,45000)==1 and phase(44999,45000,False)=='active')
    check('deadline boundary',remaining(45000,45000)==0 and phase(45000,45000,False)=='finishing')
    check('deadline overdue not confirmed',phase(90000,45000,False)=='finishing')
    check('only terminal confirmation completes',phase(90000,45000,True)=='confirmed')
    check('progress clamped',progress(-1,0,45000)==0 and progress(46000,0,45000)==1)
    check('unknown/invalid duration',progress(0,0,None) is None and progress(0,0,0) is None)
    rate=Fraction(1,10)
    check('shield wait boundary',shield(60000,0,60000,150,500,rate,True)==150)
    check('shield 120 seconds',shield(120000,0,60000,150,500,rate,True)==200)
    check('shield cap',shield(480000,0,60000,150,500,rate,True)==500)
    check('shield consolidated reference',shield(180000,120000,60000,200,500,rate,True)==250)
    check('no regen combat',shield(180000,120000,60000,200,500,rate,False)==200)
    base={'language':'es','toasts':True,'large':False}
    merged,conflicts=preference_merge(base,dict(base,large=True),dict(base,toasts=False))
    check('disjoint preference edits',merged=={'language':'es','toasts':False,'large':True} and not conflicts)
    merged,conflicts=preference_merge(base,dict(base,language='eu'),dict(base,language='en'))
    check('conflicting preference edits',conflicts==['language'] and merged['language']=='en')
    check('same final preference no conflict',preference_merge(base,dict(base,language='eu'),dict(base,language='eu'))[1]==[])
    scenarios=list(product([True,False],[True,False],['idle','travel','extraction','repair','rescue','combat','trade','nul-imminent'],['none','pending','uncertain'],[True,False]))
    for compatible,ready,activity,command,dirty in scenarios:
        decision=update_policy(compatible,ready,activity,command,dirty)
        if not compatible: assert decision=='required-block'
        elif not ready: assert decision=='not-ready'
        elif activity in {'combat','trade','nul-imminent'} or command!='none': assert decision=='defer'
        elif dirty or activity!='idle': assert decision=='confirm-with-warning'
        else: assert decision=='offer'
    check('update policy combinations',len(scenarios)==192)
    check('recheck before reload',update_policy(True,True,'idle','none',False)=='offer' and update_policy(True,True,'combat','none',False)=='defer')
    log=Log()
    for i in range(205): log.append('CONNECTION_READY','info',i,token='SECRET',body='PRIVATE')
    log.append('HEARTBEAT_TIMEOUT','warn',None)
    log.append('arbitrary SECRET','error',42)
    check('log bounded',len(log.show())==200 and log.show()[0]['durationMs']==6)
    check('log severity filter',len(log.show('warn'))==1)
    check('log allowlist privacy','SECRET' not in json.dumps(log.show()) and 'PRIVATE' not in json.dumps(log.show()))
    copy=log.show();copy[0]['code']='modified'
    check('log snapshot not mutable source',log.show()[0]['code']=='CONNECTION_READY')
    log.clear();check('log clear',not log.show())
    return {'model':'T08.10 reduced design model','checks_passed':len(checks),'checks':checks,'write_gate_combinations':len(states),'wallet_permutations':orders,'update_policy_combinations':len(scenarios),'limitations':'No Angular, real browser, network, MariaDB, service worker, integration or performance tests.'}

if __name__=='__main__':
    print(json.dumps(main(),indent=2,ensure_ascii=False))
