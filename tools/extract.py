#!/usr/bin/env python3
"""Build sim/data.json from your own copy of Element TD 4.3b.

Usage: pip install mpyq && python3 tools/extract.py path/to/map.w3x
"""
import bz2, collections, io, json, os, re, struct, sys, zlib
import mpyq

if len(sys.argv) != 2:
    sys.exit(__doc__)
raw = open(sys.argv[1], 'rb').read()
start = raw.find(b'MPQ\x1a')  # a .w3x has its own header in front of the archive
if start < 0:
    sys.exit('No MPQ archive found in ' + sys.argv[1])
a = mpyq.MPQArchive(io.BytesIO(raw[start:]), listfile=False)
fh = a.file
ss = 512 << a.header['sector_size_shift']
off = a.header['offset']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim', 'data.json')

def dec(d,key):
    s=0xEEEEEEEE;out=[];n=len(d)//4
    for v in struct.unpack('<%dI'%n,d[:n*4]):
        s=(s+a.encryption_table[0x400+(key&0xFF)])&0xffffffff
        v=(v^(key+s))&0xffffffff
        key=((((~key)<<21)+0x11111111)&0xffffffff)|(key>>11)
        s=(v+s+(s<<5)+3)&0xffffffff;out.append(v)
    return struct.pack('<%dI'%n,*out)+d[n*4:]
def get(name):
    h=a.get_hash_table_entry(name); b=a.block_table[h.block_table_index]
    key=a._hash(name.split('\\')[-1],'TABLE')
    if b.flags&0x20000: key=((key+b.offset)^b.size)&0xffffffff
    fh.seek(b.offset+off); d=fh.read(b.archived_size)
    n=(b.size+ss-1)//ss
    pos=list(struct.unpack('<%dI'%(n+1),dec(d[:4*(n+1)],key-1)))
    res=b''
    for i in range(n):
        x=dec(d[pos[i]:pos[i+1]],key+i); exp=min(ss,b.size-len(res))
        if len(x)<exp:
            t=x[0]
            if t==2: x=zlib.decompress(x[1:])
            elif t==16: x=bz2.decompress(x[1:])
            else: raise ValueError('compression %d'%t)
        res+=x
    return res

def find(*names):
    return [n for n in names if a.get_hash_table_entry(n)]

def text(name):
    return get(name).decode('utf-8', 'replace').splitlines()

SCRIPT = find('Scripts\\war3map.j', 'war3map.j')[0]
RACES = ['Human', 'Orc', 'Undead', 'NightElf', 'Neutral', 'Campaign']
STRINGS = find(*['Units\\%sUnit%s.txt' % (r, k) for r in RACES for k in ('Strings', 'Func')])

def slk(p):
    cells=collections.defaultdict(dict);x=y=0
    for l in text(p):
        if not l.startswith('C;'): continue
        for part in l.rstrip('\r\n').split(';')[1:]:
            if part[0]=='X':x=int(part[1:])
            elif part[0]=='Y':y=int(part[1:])
            elif part[0]=='K':cells[y][x]=part[1:].strip('"')
    h=cells[1];return {r[1]:{h[k]:v for k,v in r.items()} for i,r in cells.items() if i>1 and 1 in r}
B=slk('Units\\UnitBalance.slk');W=slk('Units\\UnitWeapons.slk');A=slk('Units\\UnitAbilities.slk')
S=collections.defaultdict(dict)
for f in STRINGS:
    sec=None
    for l in text(f):
        l=l.strip()
        if l.startswith('['):sec=l[1:l.index(']')]
        elif '=' in l and sec: k,v=l.split('=',1);S[sec][k]=v
def clean(s):return re.sub(r'\|c[0-9a-fA-F]{8}|\|r','',s).replace('|n',' ').strip('"')

j='\n'.join(text(SCRIPT))
num=lambda k:int(k[1:],16) if k[0]=='$' else int(k)
EL={num(k):v for k,v in re.findall(r"set EL\[(\$[0-9A-F]+|\d+)\]='(\w{4})'",j)}
HP={num(k):float(v) for k,v in re.findall(r'set W\[(\$[0-9A-F]+|\d+)\]=([\d.]+)',j)}
arm={'small':'W','medium':'F','large':'N','normal':'L','hero':'D','divine':'E','none':'C'}
waves=[{'hp':HP[i+1],'armor':arm[B[EL[i]]['defType']],'kind':B[EL[i]].get('type','_')} for i in range(60)]
E={'Light':'L','Darkness':'D','Water':'W','Fire':'F','Nature':'N','Earth':'E','Composite':'C'}
towers=[]
for u,b in B.items():
    s=S.get(u,{});tip=clean(s.get('Ubertip',''));name=clean(s.get('Name',''))
    m=re.search(r'\(([^)]*)\)',tip);t=re.search(r'Type:\s*(\w+)',tip);cost=b.get('goldcost')
    if not(m and t and cost and u[0] in 'hn'):continue
    els=[E[x.strip()] for x in m.group(1).split('+') if x.strip() in E]
    if not els:continue
    w=W.get(u,{});d=w.get('dmgplus1');ab=tip.split('Ability:')[-1].strip() if 'Ability:' in tip else ''
    towers.append({'id':u,'name':name,'cost':int(cost),'els':els,'type':E[t.group(1)],'dmg':int(d)+1 if d and d!='-' else 0,'cd':float(w.get('cool1') or 1),'splash':w.get('weapTp1')=='msplash','ability':'' if ab=='None' else ab})
json.dump({'towers':towers,'waves':waves},open(OUT,'w'),indent=1)
print('%d towers, %d waves -> %s' % (len(towers), len(waves), OUT))
