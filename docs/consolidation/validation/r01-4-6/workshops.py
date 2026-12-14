import hashlib,hmac,collections,json
M=2**32
def below(s,scope,n):
 for i in range(M):
  x=int.from_bytes(hmac.digest(s,f'void-rng-v1|{scope}|{i}'.encode(),'sha256')[:4],'big')
  if x<M-M%n:return x%n
 raise ValueError('exhausted')
from pathlib import Path
catalog=Path(__file__).resolve().parents[3]/'catalogs/components.json'
models=json.loads(catalog.read_text())['components']
pools={t:sorted(c['code'] for c in models if c['tier']==t) for t in range(1,6)}
assert [len(pools[t]) for t in range(1,6)]==[18,18,19,19,19]
assert len({c['code'] for c in models})==93
weights=[40,25,18,12,5]; limits=[(3,8,2,5),(5,12,2,4),(8,16,1,3),(10,20,1,2),(12,25,1,2)]
counts=collections.Counter();stocks=collections.Counter(); coeff=0
for t in range(1,6):
 for i in range(1000):
  s=hashlib.sha256(f'r015-workshop-{t}-{i}'.encode()).digest()[:16];p={k:v.copy() for k,v in pools.items() if k<=t};lo,hi,ql,qh=limits[t-1];n=lo+below(s,'planet.1.installation.workshop.catalog.product_count',hi-lo+1);selected=[]
  for j in range(n):
   scope=f'planet.1.installation.workshop.catalog.product_selection.{j}'
   if j==0:k=t
   else:
    w=below(s,scope+'.category',sum(weights[k-1] for k,v in p.items() if v))
    for k,v in p.items():
     if not v:continue
     if w<weights[k-1]:break
     w-=weights[k-1]
   item=p[k].pop(below(s,scope+'.component',len(p[k])));selected.append(item);q=ql+below(s,'planet.1.installation.workshop.catalog.base_quantity.'+item,qh-ql+1);assert ql<=q<=qh;stocks[t]+=q
  assert len(set(selected))==n and int(selected[0][-2:])==t and all(int(c[-2:])<=t for c in selected);counts[t]+=n
  for pool in pools.values():
   for item in pool:
    c=8000+below(s,'planet.1.installation.workshop.catalog.price_coefficient.'+item,4001);assert 8000<=c<=12000;coeff+=1
print(json.dumps({"products_by_tier":dict(counts),"stock_by_tier":dict(stocks),"coefficients":coeff,"products":sum(counts.values()),"stock":sum(stocks.values()),"workshops":5000},sort_keys=True,indent=2))
