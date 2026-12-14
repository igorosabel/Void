import hashlib,hmac,random,collections,itertools,json
M=2**32
master=bytes(range(32))
def below(seed,s,n):
 for i in range(M):
  x=int.from_bytes(hmac.digest(seed,f'void-rng-v1|{s}|{i}'.encode(),'sha256')[:4],'big')
  if x<M-M%n:return x%n
 raise ValueError('exhausted')
def seed(p):return hmac.digest(master,f'void-node-v1|{p[0]}|{p[1]}'.encode(),'sha256')[:16]
def d2(a,b):return sum((x-y)**2 for x,y in zip(a,b))
def shuffle(s,scope,ls):
 ls=sorted(ls)
 for i in range(len(ls)-1,0,-1):
  j=below(s,f'{scope}.{i}',i+1);ls[i],ls[j]=ls[j],ls[i]
 return ls
off=[(x,y) for x in range(-30,31) for y in range(-30,31) if 100<=x*x+y*y<=900]
# isolated ordinary connected graph reference; no corridor simulation
adj={(0,0):{(20,0)},(20,0):{(0,0)}};resolved={};buckets=collections.defaultdict(set)
def add(p):buckets[p[0]//32,p[1]//32].add(p)
for p in adj:add(p)
def near(p,r):
 return set().union(*(buckets[i,j] for i in range((p[0]-r)//32,(p[0]+r)//32+1) for j in range((p[1]-r)//32,(p[1]+r)//32+1)))
def plan(p):
 s=seed(p); old=[q for q in near(p,30) if q!=p and q not in adj[p] and q not in resolved and len(adj[q])<3 and 100<=d2(p,q)<=900]; neighbors=near(p,40)
 new=[(p[0]+dx,p[1]+dy) for dx,dy in off if all(d2((p[0]+dx,p[1]+dy),q)>=100 for q in neighbors)]
 # existing and new each ordered once per slot, plus kind priority
 orders=[]
 for k in range(3-len(adj[p])):
  pref='new' if below(s,f'topology.optional.{k}.kind',100)<85 else 'existing'
  groups={'new':shuffle(s,f'topology.optional.{k}.new_order',new),'existing':shuffle(s,f'topology.optional.{k}.existing_order',old)}
  orders.append([(kind,q) for kind in (pref,'existing' if pref=='new' else 'new') for q in groups[kind]])
 def find(n,chosen=()):
  if n==0:return chosen
  for k,q in orders[len(chosen)]:
   if any(q==r or (k==t=='new' and d2(q,r)<100) for t,r in chosen):continue
   v=find(n-1,chosen+((k,q),))
   if v is not None:return v
  return None
 plans={g:find(g-len(adj[p])) for g in range(len(adj[p]),4)}
 feasible=[g for g,v in plans.items() if v is not None];w=[15,45,40];z=below(s,'topology.degree',sum(w[g-1] for g in feasible))
 for g in feasible:
  if z<w[g-1]:break
  z-=w[g-1]
 for k,q in plans[g]:
  if k=='new':adj[q]=set();add(q)
  adj[p].add(q);adj[q].add(p)
 resolved[p]=g
 return plans[g]
counts=collections.Counter();r=random.Random(508)
for i in range(300):
 pool=sorted(set(adj)-set(resolved))
 if not pool:break
 p=r.choice(pool);counts.update(k for k,q in plan(p))
assert all(len(v)<=3 and all(p in adj[q] and 100<=d2(p,q)<=900 for q in v) for p,v in adj.items())
assert all(d2(p,q)>=100 for p,q in itertools.combinations(adj,2))
assert all(len(adj[p])==v for p,v in resolved.items())
seen=set();stack=[(0,0)]
while stack:
 p=stack.pop()
 if p in seen:continue
 seen.add(p);stack.extend(adj[p]-seen)
assert seen==set(adj)
print(json.dumps({"offsets":len(off),"nodes":len(adj),"edges":sum(map(len,adj.values()))//2,"resolved":len(resolved),"pending":len(adj)-len(resolved),"connections":dict(counts),"degrees":dict(collections.Counter(resolved.values()))},sort_keys=True,indent=2))
