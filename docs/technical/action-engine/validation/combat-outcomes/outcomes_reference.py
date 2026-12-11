#!/usr/bin/env python3
"""T06.7C reference only; Random is a public test fixture, not game RNG."""
from bisect import bisect_right
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb
import json
from random import Random

RULES = [(10000,'uncommon',20,40,'rare',3,6,25),
         (25000,'rare',12,24,'very_rare',2,4,25),
         (50000,'very_rare',8,15,'exceptional',1,2,15),
         (100000,'very_rare',15,25,'exceptional',2,4,35),
         (200000,'very_rare',25,40,'exceptional',3,6,100)]
CAT = {'uncommon':['aluminium','titanium','nickel','oxygen','methane'],
       'rare':['cobalt','lithium','silver','helium','argon'],
       'very_rare':['gold','platinum','iridium','neon','xenon'],
       'exceptional':['krysalita','asterita','eterion','umbracita','nihilium']}
EXCLUSIVE={'umbracita','nihilium'}

def loss_credits(value,pct,balance,reserved):
    assert value>=0 and 10<=pct<=50 and 0<=reserved<=balance
    return min(balance-reserved,value*pct//100)

def sample_counts(counts, randbelow, k=None):
    """Draw labelled units without materialising them; counts in canonical entry order."""
    assert all(type(q) is int and q>=0 for q in counts)
    n=sum(counts)
    if k is None: k=n//2+(randbelow(2) if n%2 else 0)
    assert 0<=k<=n
    remaining=list(counts); selected=[0]*len(counts)
    # Fenwick tree over current counts, prefix search for each draw.
    m=len(counts); tree=[0]*(m+1)
    for i,q in enumerate(counts,1):
        j=i
        while j<=m: tree[j]+=q; j+=j&-j
    for _ in range(k):
        target=randbelow(n); i=0; step=1<<(m.bit_length()-1)
        while step:
            j=i+step
            if j<=m and tree[j]<=target: target-=tree[j]; i=j
            step>>=1
        assert i<m and remaining[i]>0
        remaining[i]-=1; selected[i]+=1; n-=1; j=i+1
        while j<=m: tree[j]-=1; j+=j&-j
    return selected

def distribute(lines,free):
    """(good, quantity, unit_space) in original entry or loot order."""
    assert free>=0
    out=[]
    for good,q,space in lines:
        assert q>=0 and space>0
        recovered=min(q,free//space); free-=recovered*space
        out.append(dict(good=good,offered=q,recovered=recovered,destroyed=q-recovered))
    return out,free

def loot(level,rng):
    v,r,a,b,s,c,d,p=RULES[level-1]
    credits=v*rng.randint(10,50)//100
    lines=[(rng.choice(CAT[r]),rng.randint(a,b),1)]
    if rng.randrange(100)<p: lines.append((rng.choice(CAT[s]),rng.randint(c,d),1))
    return credits,lines

def main():
    checks=[]
    def check(name,condition):
        assert condition,name
        checks.append(name)
    check('loss limited by free balance',loss_credits(50000,35,18000,8000)==10000)
    check('fully reserved balance',loss_credits(50000,50,18000,18000)==0)
    check('floor credit amount',loss_credits(101,10,1000,0)==10)
    check('large integer intermediate',loss_credits(2**63-1,50,2**63-1,0)==(2**63-1)//2)
    check('empty cargo',sample_counts([],lambda n:0)==[])
    check('one item lower',sample_counts([1],lambda n:0)==[0])
    check('one item upper',sample_counts([1],lambda n:n-1)==[1])
    # All ordered draw ranks for N=5,k=2: each has probability 1/20.
    counts=Counter()
    for a,b in product(range(5),range(4)):
        draws=iter([a,b]); counts[tuple(sample_counts([2,2,1],lambda n:next(draws),2))]+=1
    expected={x:Fraction(comb(2,x[0])*comb(2,x[1])*comb(1,x[2]),comb(5,2)) for x in product(range(3),range(3),range(2)) if sum(x)==2}
    check('exhaustive multivariate hypergeometric', {x:Fraction(n,20) for x,n in counts.items()}==expected)
    check('zero-count entry',sample_counts([0,5,0],lambda n:0,2)==[0,2,0])
    lines,free=distribute([('iron',25,1),('gold',6,1),('armor',1,30),('oxygen',15,1)],35)
    check('ordered partial and indivisible recovery',[r['recovered'] for r in lines]==[25,6,0,4] and free==0)
    check('conservation',all(r['offered']==r['recovered']+r['destroyed'] for r in lines))
    check('full cargo',distribute([('iron',20,1)],0)[0][0]['destroyed']==20)
    check('capacity includes other commitments',distribute([('iron',20,1)],100-80-15)[0][0]['recovered']==5)
    check('principal before additional',[r['recovered'] for r in distribute([('gold',15,1),('nihilium',5,1)],16)[0]]==[15,1])
    rng=Random(20261211); n=60000; sums=[0,0,0]; dist=Counter()
    for _ in range(n):
        x=sample_counts([80,15,5],rng.randrange)
        assert sum(x)==50 and all(0<=a<=b for a,b in zip(x,[80,15,5]))
        for i,v in enumerate(x): sums[i]+=v
        dist[x[2]]+=1
    check('sample means close to half',all(abs(s/n-e)<.05 for s,e in zip(sums,[40,7.5,2.5])))
    odd=Counter(sum(sample_counts([5,2],rng.randrange)) for _ in range(n))
    check('odd rounding equiprobable',abs(odd[3]/n-.5)<.01)
    stats=[]; trials=50000
    for level in range(1,6):
        exclusive=extra=credits=units=received=exclusive_received=0; freq=Counter()
        for _ in range(trials):
            cr,ls=loot(level,rng); credits+=cr; units+=sum(q for _,q,_ in ls); extra+=len(ls)==2
            exclusive+=any(g in EXCLUSIVE for g,_,_ in ls)
            for g,q,_ in ls: freq[g]+=1
            rec,_=distribute(ls,30); received+=sum(r['recovered'] for r in rec)
            exclusive_received+=any(r['good'] in EXCLUSIVE and r['recovered'] for r in rec)
            assert all(r['offered']==r['recovered']+r['destroyed'] for r in rec)
        p=RULES[level-1][-1]/100
        check(f'level {level} extra probability',abs(extra/trials-p)<.01)
        check(f'level {level} exclusive probability',abs(exclusive/trials-(p*.4 if level>=3 else 0))<.01)
        stats.append(dict(level=level,trials=trials,extra=extra,exclusive=exclusive,mean_credits=credits/trials,mean_units=units/trials,mean_recovered_capacity_30=received/trials,exclusive_recovered_capacity_30=exclusive_received,resource_lots=dict(sorted(freq.items()))))
    result=dict(seed=20261211,checks=checks,exhaustive_draws=20,grouped_trials=n,grouped_means=[s/n for s in sums],grouped_small_category_distribution=dict(sorted(dist.items())),odd_trials=n,odd_rounding=dict(sorted(odd.items())),loot_stats=stats,example_recovery=lines,example_free=free)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__': main()
