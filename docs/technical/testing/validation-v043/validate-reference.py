#!/usr/bin/env python3
"""Independent design references, not implementation tests (Python 3.10+)."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse, hashlib, hmac, json, math, re, struct, unicodedata
EXPECTED={'TESTENV':12,'UNIT':16,'DBINT':20,'RESTINT':24,'WSINT':30,'CONC':24,'REC':14,'SIM':32,'SECVAL':36,'UIVAL':36,'QAVAL':16}
COLORS=['#090E16','#101823','#151E2B','#1E2A3A']
BORDERS=['#2C3B4D','#65788F','#7EB5EB']
PRIMARIES=['#659BD3','#8C9EAE','#CE8753','#4DAAA0','#A283CB','#C0A054']
VIEWPORTS=[(320,568),(390,844),(844,390),(768,1024),(1024,768),(1280,720),(1920,1080),(2560,1440)]

def refill(u,cap,interval,delta):
    return u+min(max(0,delta),cap*interval-u)

def luminance(color):
    c=[int(color[i:i+2],16)/255 for i in (1,3,5)]
    return sum(k*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for k,v in zip((.2126,.7152,.0722),c))

def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)

def models():
    for t,expected in [(-1,0),(0,0),(59999,0),(60000,1),(90000,1),(120000,2),(300000,5),(600000,5)]:
        u=refill(0,5,60000,t)
        assert u==min(300000,max(0,t)) and u//60000==expected
    for u,a,b in product((0,59999,299999),(0,1,59999,120000),(0,1,60000)):
        v=refill(refill(u,5,60000,a),5,60000,b)
        independent=min(F(5),F(u,60000)+F(a+b,60000))
        assert F(v,60000)==independent==F(refill(u,5,60000,a+b),60000)
    # Saturation must not carry hidden credit; backward time cannot renew.
    assert refill(300000-60000,5,60000,0)==240000
    assert refill(123,5,60000,-500)==123
    assert (2**63-1)+min(500,2**64-1-(2**63-1)) <= 2**64-1
    # RFC 6238 Appendix B SHA1 eight-digit known vectors, then six-digit reduction.
    for t,expected in [(59,'94287082'),(1111111109,'07081804'),(1111111111,'14050471'),(1234567890,'89005924'),(2000000000,'69279037'),(20000000000,'65353130')]:
        mac=hmac.new(b'12345678901234567890',struct.pack('>Q',t//30),hashlib.sha1).digest()
        off=mac[-1]&15; value=int.from_bytes(mac[off:off+4],'big')&0x7fffffff
        assert f'{value%100000000:08d}'==expected and f'{value%1000000:06d}'==expected[-6:]
    canonical=lambda s:unicodedata.normalize('NFC',s).casefold()
    assert canonical('DarkStar')==canonical('darkstar')
    assert canonical('Straße')==canonical('STRASSE')
    assert canonical('Águila')!=canonical('Aguila')
    assert 1+24+20+16==61
    matrix=list(product(range(6),range(6),range(3),VIEWPORTS,range(2)))
    assert len(matrix)==len(set(matrix))==1728
    for border,surface in product(BORDERS,COLORS):
        assert (contrast(border,surface)>=3)==(border!=BORDERS[0])
    for color in PRIMARIES: assert contrast(color,COLORS[0])>6
    print('Contrastes superficie elevada:', ', '.join(f'{c}: {contrast(c,COLORS[-1]):.4f}' for c in BORDERS))
    for period,theta,direction in product((180,300,600),(0,.3,1.5,3.0),(-1,1)):
        pos=lambda t:(math.cos(theta+direction*2*math.pi*((t%period)/period)),math.sin(theta+direction*2*math.pi*((t%period)/period)))
        p=pos(0); full=pos(period); half=pos(period/2)
        assert math.dist(p,full)<1e-12 and math.dist((-p[0],-p[1]),half)<1e-12
    for a,b in [(2**53,2**53+1),(-2**53,-2**53-1),(2**62,2**62+1)]:
        assert float(b-a) in (-1,1) and float(b)-float(a)==0
    shield=lambda t:min(F(500),150+F(500,10)*max(0,t-60)/60)
    assert [shield(t) for t in (0,60,120,480)]==[150,150,200,500]
    assert min(F(500),200+F(500,10)*max(0,120-max(120,60))/60)==200
    assert F(1000,1100)>F(90,100)
    print('Modelos v0.43.0 OK: cuota8/36, TOTP6, Unicode3, MFA61B, matriz1728, contraste12+6, órbita48, coordenadas3, escudo4+referencia consolidada, cobertura ponderada. No pruebas de aplicaciones.')

def docs(root):
    d=root/'docs'; testing=d/'technical/testing'
    rows=re.findall(r'^\| ([A-Z]+-\d\d) \|.*\| Aprobado / previsto \|$',(testing/'validation-registry.md').read_text(encoding='utf-8'),re.M)
    # v0.44.0: retain the historical eleven families as the registry grows.
    rows=[x for x in rows if x.split('-')[0] in EXPECTED]
    assert len(rows)==len(set(rows))==260
    assert Counter(x.split('-')[0] for x in rows)==EXPECTED
    for p,n in EXPECTED.items(): assert {x for x in rows if x.startswith(p+'-')}=={f'{p}-{i:02}' for i in range(1,n+1)}
    idx=(d/'technical/testing.md').read_text(encoding='utf-8')
    assert ('T13.1–11 aprobados (11/12)' in idx or 'T13.1–11 aprobados (11/12, 91,7 %)' in idx) and 'siguiente T13.12' in idx
    for name in ('09-security-privacy-abuse.md','10-frontend-ui-pwa.md','11-quality-coverage-ci.md'):
        assert f'(testing/{name}) | Aprobado |' in idx and (testing/name).is_file()
    assert 'TDD v0.43.0' in (d/'continuity.md').read_text(encoding='utf-8')
    sec=(d/'technical/security/threat-register.md').read_text(encoding='utf-8')
    threats=re.findall(r'^\| (SEC-\d{3}) \|[^\n]*?\| (Alta|Crítica) \|',sec,re.M)
    assert len(threats)==len(set(x[0] for x in threats))==22
    assert Counter(v for _,v in threats)=={'Alta':15,'Crítica':7}
    visual=json.loads((d/'catalogs/visual-design.json').read_text(encoding='utf-8')); colors=visual['semantic_colors']
    assert [colors[k] for k in ('--vui-background','--vui-surface-navigation','--vui-surface','--vui-surface-elevated')]==COLORS
    assert [colors[k] for k in ('--vui-border-color','--vui-border-functional','--vui-focus-color')]==BORDERS
    assert set(x['primary'] for x in visual['software_themes'].values())==set(PRIMARIES)
    assert [tuple(x) for x in visual['viewports']]==VIEWPORTS
    assert len(visual['software_themes'])==len(visual['cockpit_profiles'])==6 and len(visual['lighting'])==3
    assert sum(map(len,visual['candidate_families'].values()))==49
    assert 'SESSION_CONTEXT_CHANGED' in (d/'technical/api-contract.md').read_text(encoding='utf-8')
    print('Registro 260/260; 22 SEC; catálogo visual y checkpoint v0.43.0 OK')

if __name__=='__main__':
    if not __debug__: raise SystemExit('No ejecutar con python -O')
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--standalone',action='store_true');args=p.parse_args()
    models()
    if not args.standalone: docs(Path(__file__).resolve().parents[4])
