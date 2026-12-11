#!/usr/bin/env python3
"""T05.8A: proposed geometry, independent static validation. No database or private RNG."""
from collections import Counter, defaultdict
from itertools import combinations
import json
import random
from pathlib import Path
HOMES=[('Sol',0,0,0,-1,20),('Axiom',400,0,0,-1,28),('Kharos',680,460,1,0,22),('Thalassa',480,800,0,1,27),('Aetheris',-60,800,0,1,22),('Litharis',-260,460,-1,0,28)]
def d2(a,b): return (a[0]-b[0])**2+(a[1]-b[1])**2
def sign(x): return (x>0)-(x<0)
def leg(start,end,count):
    x,y=start; X,Y=end
    a,b=abs(X-x)//20,abs(Y-y)//20
    assert (X-x)%20==0 and (Y-y)%20==0
    n=max(a,b); extra=count-n; D=min(a,b)
    assert 0<=extra<=D
    base=[(x+20*sign(X-x)*((2*k*a+n)//(2*n)),y+20*sign(Y-y)*((2*k*b+n)//(2*n))) for k in range(n+1)]
    split={(2*k+1)*D//(2*extra) for k in range(extra)} if extra else set()
    result=[start]; j=0
    for p,q in zip(base,base[1:]):
        if p[0]!=q[0] and p[1]!=q[1]:
            if j in split: result.append((q[0],p[1]))
            j+=1
        result.append(q)
    assert j==D and len(result)==count+1
    return result

def local(h,p):
    _,x,y,dx,dy,_=h
    return ((p[0]-x)*dx+(p[1]-y)*dy, -(p[0]-x)*dy+(p[1]-y)*dx)
def protected(h,p):
    t,u=local(h,p); return t>=9 and abs(u)<=17

def main():
    nodes=[]; edges=[]; legs=[]; frontiers=[]
    for i,h in enumerate(HOMES):
        name,x,y,dx,dy,count=h; next_h=HOMES[(i+1)%6]
        start=(x,y); end=tuple(next_h[1:3]); p=leg(start,end,count)
        le=list(zip(p,p[1:])); nodes.extend(p[:-1]);edges.extend(le)
        legs.append(dict(origin=name,destination=next_h[0],steps=count,orthogonal=sum(d2(a,b)==400 for a,b in le),diagonal=sum(d2(a,b)==800 for a,b in le),coordinates=p))
        frontiers.append((x+20*dx,y+20*dy))
    assert len(nodes)==147 and len(set(nodes))==147 and len(edges)==147
    nodes.extend(frontiers);edges.extend(zip([tuple(h[1:3]) for h in HOMES],frontiers))
    assert len(nodes)==len(set(nodes))==len(edges)==153
    assert len({tuple(sorted(e)) for e in edges})==153
    assert all(100<=d2(a,b)<=900 for a,b in edges)
    min_d2=min(d2(a,b) for a,b in combinations(nodes,2)); assert min_d2==400
    adj=defaultdict(set)
    for a,b in edges: adj[a].add(b);adj[b].add(a)
    degrees=Counter(map(len,adj.values()));assert degrees=={1:6,2:141,3:6}
    seen={nodes[0]};stack=list(seen)
    while stack:
        for p in adj[stack.pop()]-seen: seen.add(p);stack.append(p)
    assert len(seen)==153
    for h,f in zip(HOMES,frontiers):
        assert [p for p in nodes if protected(h,p)]==[f]
        assert local(h,f)==(20,0)
        assert len(adj[f])+1<=3
    # Exhaustive local checks of all combinations of old/new absolute lateral offsets.
    deltas=[a*a+(v-u)**2 for a in range(18,25) for u in range(-8,9) for v in range(-8,9)]
    assert len(deltas)==2023 and min(deltas)==324 and max(deltas)==832
    # All previous same-corridor points differ longitudinally by >=18 (or >=36 for non-neighbors).
    # Any foreign point outside the strip is >=10 ly away: t<=8 or |u|>=18.
    for t in range(18,49):
        for u in range(-8,9):
            assert t-8>=10 and 18-abs(u)>=10
    # Protected strips are axis-aligned integer rectangles, with unbounded outward end.
    inf=float('inf'); strips=[]
    for _,x,y,dx,dy,_ in HOMES:
        if dx==1: rect=(x+9,inf,y-17,y+17)
        elif dx==-1: rect=(-inf,x-9,y-17,y+17)
        elif dy==1: rect=(x-17,x+17,y+9,inf)
        else: rect=(x-17,x+17,-inf,y-9)
        strips.append(rect)
    assert all(a[1]<b[0] or b[1]<a[0] or a[3]<b[2] or b[3]<a[2] for a,b in combinations(strips,2))
    # Smoke test: 1000 successive extensions per corridor with a fixed test RNG.
    # Not the production HMAC RNG and not a simulation of optional topology.
    rng=random.Random(508); buckets=defaultdict(list)
    def add_point(p):
        rx,ry=p[0]//32,p[1]//32
        assert all(d2(p,q)>=100 for i in range(rx-1,rx+2) for j in range(ry-1,ry+2) for q in buckets[i,j])
        buckets[rx,ry].append(p)
    for p in nodes: add_point(p)
    for h,f in zip(HOMES,frontiers):
        _,x,y,dx,dy,_=h; t,u=local(h,f); old=f
        for _ in range(1000):
            t+=rng.randint(18,24);u=rng.randint(-8,8)
            new=(x+t*dx-u*dy,y+t*dy+u*dx)
            assert protected(h,new) and 100<=d2(old,new)<=900
            assert all(not protected(other,new) for other in HOMES if other!=h)
            add_point(new);old=new
    # Individual validity does not imply joint validity.
    origin=(0,0);c1=(20,0);c2=(22,0)
    assert all(100<=d2(origin,c)<=900 for c in (c1,c2)) and d2(c1,c2)<100
    ring=sum(100<=x*x+y*y<=900 for x in range(-30,31) for y in range(-30,31));assert ring==2516
    data=dict(status='proposal',nodes=nodes,edges=edges,legs=legs,frontiers=[dict(home=h[0],point=f,direction=h[3:5]) for h,f in zip(HOMES,frontiers)],validation=dict(node_count=153,edge_count=153,connected=True,minimum_squared_distance=min_d2,degree_counts=dict(degrees),ring_offsets=ring,corridor_step_combinations=len(deltas),corridor_step_squared_range=[min(deltas),max(deltas)],disjoint_protected_strips=True,smoke_test_successors=6000,joint_conflict_example=True))
    output=Path(__file__).with_name('void-topology-proposal.json');output.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in data.items() if k not in ('nodes','edges','legs')},ensure_ascii=False))
    for l in legs:print(l['origin'],l['destination'],l['steps'],l['orthogonal'],l['diagonal'])
if __name__=='__main__': main()
