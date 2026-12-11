import json, random
from pathlib import Path
from void_rng import *
master=bytes(range(32)).hex(); seed=node_seed(master,'-32','14'); vs=[]
def put(name,op,**kwargs):
    v=dict(name=name,op=op,**kwargs)
    try:v['expected']=evaluate(v)
    except (ValueError,TypeError,OverflowError):v['expected']={'error':True}
    vs.append(v)
for i,(x,y) in enumerate([(0,0),(-32,14),(400,0),(-260,460),(MIN64,MAX64),(MAX64,MIN64)]):put(f'node_{i}','node',master=master,x=str(x),y=str(y))
for i in range(3):put(f'raw_{i}','raw',seed=seed,scope='system.type',counter=i)
for i,n in enumerate([1,2,100,119,2516,65536,2147483649,M-1,M]):put(f'bound_{n}','below',seed=seed,scope=f'test.bound.{i}',n=n)
for i in range(1000):
    s=f'test.rejection.{i}';result=below(seed,s,2147483649)
    if result['counter']>=3:put('multiple_rejections','below',seed=seed,scope=s,n=2147483649);break
for i,(lo,hi) in enumerate([(-230,-20),(0,100),(5000,20000),(-2147483648,2147483647),(MAX64-2,MAX64),(MIN64,MIN64+2),(MAX64-(M-1),MAX64),(3,3)]):put(f'int_{i}','int',seed=seed,scope=f'test.int.{i}',lo=str(lo),hi=str(hi))
entries=[['nul',2],['sanctuary',8],['ordinary',90],['unavailable',0]]
for i,e in enumerate([entries,list(reversed(entries))]):put(f'weighted_order_{i}','weighted',seed=seed,scope='system.type',entries=e)
for i,items in enumerate([['gamma','beta','alpha','delta'],['delta','alpha','gamma','beta']]):put(f'shuffle_order_{i}','shuffle',seed=seed,scope='test.shuffle',items=items)
for i,(x,y) in enumerate([(0,0),(-32,14),(400,0),(200,0),(123456,-987654),(MIN64,MAX64),(MAX64,MIN64),(MAX64,MAX64)]):put(f'influence_{i}','influence',x=str(x),y=str(y))
for e in [1,3,4]:put(f'influence_exp_{e}','influence',x='-32',y='14',exponent=e)
for i,x in enumerate(['-0','01','+1','9223372036854775808','-9223372036854775809']):put(f'bad_coord_{i}','node',master=master,x=x,y='0')
for i,s in enumerate(['','x..y','x.01','x|y','é','x\n','x'*257]):put(f'bad_scope_{i}','raw',seed=seed,scope=s,counter=0)
for i,c in enumerate([-1,M]):put(f'bad_counter_{i}','raw',seed=seed,scope='test',counter=c)
for i,n in enumerate([0,M+1]):put(f'bad_bound_{i}','below',seed=seed,scope='test',n=n)
for i,e in enumerate([[],[['a',0]],[['a',1],['a',2]],[['a',-1]],[['a',M],['b',1]],[['a|b',1]]]):put(f'bad_weights_{i}','weighted',seed=seed,scope='test',entries=e)
for i,(lo,hi) in enumerate([(5,4),(MIN64,MAX64),(0,M)]):put(f'bad_int_{i}','int',seed=seed,scope='test',lo=str(lo),hi=str(hi))
put('bad_key','raw',seed=seed.upper(),scope='test',counter=0)
for i,items in enumerate([[],['alpha'],['alpha','alpha']]):put(f'shuffle_edge_{i}','shuffle',seed=seed,scope='test.shuffle',items=items)
put('shuffle_bad_scope','shuffle',seed=seed,scope='x..y',items=[])
for i,entries in enumerate([
    [['terrestrial',['4','0.2']],['desert',['15','2']],['frozen',['12','0.1']],['none',['0']]],
    [['a',['0.000001']],['b',['0.000002']],['c',['0.000004']]],
    [['a',['999999.999999','999999.999999']],['b',['999999.999999','999999.999999']]],
    [['a',['0.25','1.5']],['b',['1','0.75','2']]],
    [['a',['0']],['b',['0.000000']]],
    [['a',['999999.999999']],['b',['0.000001']]],
    [['a',['1.0000001']]],
    [['a',['1e-2']]],
]):put(f'decimal_{i}','decimal_weights',entries=entries)
# 1000 reproducible varied bounds, not a statistical validation of the generator.
r=random.Random(582026)
for i in range(1000):put(f'bulk_{i}','below',seed=seed,scope=f'test.bulk.{i}',n=r.randint(1,M))
Path(__file__).with_name('vectors.json').write_text(json.dumps({'contract':'void-rng-v1','test_master_public':master,'vectors':vs},indent=2)+'\n')
print('vectors:',len(vs),'valid:',sum(v['expected']!={'error':True} for v in vs),'errors:',sum(v['expected']=={'error':True} for v in vs));print('seed:',seed)
for v in vs[:40]:print(v['name'],v['expected'])
