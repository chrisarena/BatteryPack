import concurrent.futures,json,pathlib,requests
D=pathlib.Path(__file__).resolve().parent / 'data'
IDS='gB3dddy4 qBjqc9js 5fx5TYxT rrgdbzGt YTV4GrGd rjkYR3Gp c29cxfV2'.split()
def fetch(i):
 s=requests.Session()
 for e in ['map_info','timestamps','filenames2']:
  p=D/f'{i}.{e}.json'
  if not p.exists():
   r=s.get(f'https://scmscx.com/api/uiv2/{e}/{i}',timeout=40);r.raise_for_status();p.write_text(json.dumps(r.json(),indent=2))
 info=json.loads((D/f'{i}.map_info.json').read_text());p=D/f'{i}.chk'
 if not p.exists():
  r=s.get('https://scmscx.com/api/chk/'+info['meta']['chkhash'],timeout=40);r.raise_for_status();p.write_bytes(r.content)
 return i,info['scenario_description']
if __name__=='__main__':
 D.mkdir(parents=True, exist_ok=True)
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
  for r in ex.map(fetch,IDS):print(r,flush=True)
