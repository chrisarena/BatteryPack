"""Compare recovered Basketball Street data without treating filenames as ancestry."""
import sys,json,struct,collections,hashlib,difflib
from pathlib import Path
from datetime import datetime
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from lineages.temple_siege import read_sections, read_terrain
D=Path(__file__).resolve().parent / 'data'
IDS='gB3dddy4 qBjqc9js 5fx5TYxT rrgdbzGt YTV4GrGd rjkYR3Gp c29cxfV2'.split()
S={};T={};META={};STR={}
for i in IDS:
 chk=(D/f'{i}.chk').read_bytes();info=json.loads((D/f'{i}.map_info.json').read_text());assert hashlib.sha256(chk).hexdigest()==info['meta']['chkhash']
 sec,tail=read_sections(chk);s={k:(b''.join(v) if k in [b'UNIT',b'TRIG',b'MBRF'] else v[-1]) for k,v in sec.items()};S[i]=s
 raw=sec[b'STR '][-1];count=struct.unpack_from('<H',raw)[0];ss=[]
 for n in range(1,min(count,(len(raw)-2)//2)+1):
  off=struct.unpack_from('<H',raw,n*2)[0];ss.append(raw[off:].split(b'\0',1)[0].decode('cp949',errors='replace'))
 STR[i]=ss
 ts=json.loads((D/f'{i}.timestamps.json').read_text());valid=[t for t in ts if t>=datetime(1998,1,1).timestamp()]
 META[i]={'first_timestamp':min(valid),'first_seen':datetime.fromtimestamp(min(valid)).isoformat(),'unique_uploads':len({t%3600 for t in valid}),'description':info['scenario_description'],'tail':tail,'hash':info['meta']['chkhash']}
 trigs=[]
 for c in sec[b'TRIG']:
  for o in range(0,len(c)-2399,2400):
   raw=c[o:o+2400];conds=[];acts=[]
   for n in range(16):
    f=struct.unpack_from('<IIIHBBBBH',raw,n*20)
    if not f[5]:break
    conds.append(f)
   for n in range(64):
    f=struct.unpack_from('<IIIIIIHBBBBH',raw,320+n*32)
    if not f[7]:break
    acts.append(f)
   trigs.append({'record':len(trigs)+1,'conditions':conds,'actions':acts,'owners':list(n for n in range(27) if raw[2372+n]),'flags':struct.unpack_from('<I',raw,2368)[0]})
 T[i]=trigs

def sig(t):
 acts=[]
 for a in t['actions']:
  if a[9]&2 or a[7] in [8,9,12,47]:continue
  a=list(a)
  if a[7] in [17,18,19,20,21,33,34,35,36,37]:a[1]=0
  acts.append(a)
 return json.dumps([t['conditions'],acts,t['owners'],t['flags']])
def short(t):
 return dict(t,actions=[a for a in t['actions'] if a[7]!=47])
if __name__=='__main__':
 for i in sorted(IDS,key=lambda i:META[i]['first_timestamp']):
  print('\nMAP',i,META[i]);print('TRIG',len(T[i]),'DIM',struct.unpack('<HH',S[i][b'DIM ']),'UNITS',len(S[i][b'UNIT'])//36)
  for n,x in enumerate(STR[i]):
   if any(w in x.lower() for w in ['mode','skill','speed','version','fix','curve','royal','lag','change']):print('STRING',n+1,repr(x[:2000]))
 pairs=[('gB3dddy4',i) for i in IDS if i!='gB3dddy4']+[('5fx5TYxT','c29cxfV2'),('rjkYR3Gp','c29cxfV2'),('c29cxfV2','YTV4GrGd')]
 for a,b in pairs:
  print('\nPAIR',a,b)
  print('SAME SECTIONS',[k for k in S[a] if k in S[b] and S[a][k]==S[b][k]])
  sm=difflib.SequenceMatcher(None,[sig(t) for t in T[a]],[sig(t) for t in T[b]],autojunk=False)
  for tag,l,r,u,v in sm.get_opcodes():
   if tag=='equal':continue
   print('TRIG',tag,l+1,r,u+1,v)
   if r-l==v-u:
    for x,y in zip(T[a][l:r],T[b][u:v]):
     if x['conditions']!=y['conditions']:print('CONDITIONS',x['record'],x['conditions'],y['conditions'])
     if x['owners']!=y['owners']:print('OWNERS',x['record'],x['owners'],y['owners'])
     xx=[a for a in x['actions'] if a[7] not in [8,9,12,47] and not a[9]&2];yy=[a for a in y['actions'] if a[7] not in [8,9,12,47] and not a[9]&2]
     for k in range(max(len(xx),len(yy))):
      ax=xx[k] if k<len(xx) else None;ay=yy[k] if k<len(yy) else None
      if ax!=ay:print('ACTION',x['record'],k+1,ax,ay)
   else:
    for t in T[a][l:r]:print('OLD',short(t))
    for t in T[b][u:v]:print('NEW',short(t))
  print('LOCATIONS')
  for n,(x,y) in enumerate(zip(struct.iter_unpack('<IIIIHH',S[a][b'MRGN']),struct.iter_unpack('<IIIIHH',S[b][b'MRGN']))):
   if x[:4]!=y[:4]:print(n+1,x[:4],y[:4])
 (D.parent/'decoded.json').write_text(json.dumps({'metadata':META,'triggers':T,'strings':STR},indent=2))
