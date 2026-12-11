import json,gzip,collections,subprocess,re,hashlib,time,pathlib,difflib
t=time.perf_counter()
rows=[x for x in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if x['ordinal']>=1758 and x['object_state']=='commit' and x['title'] in ('edge-lab: live telemetry heartbeat [skip ci]','edge-lab: metadata heartbeat [skip ci]')]
G=['git','--git-dir=repo.git']; Z='0'*40
ids=set(h for r in rows for f in r['changes'] for h in f[3:5] if h!=Z)
p=subprocess.Popen(G+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE); blobs={}
for h in sorted(ids):
 p.stdin.write((h+'\n').encode());p.stdin.flush()
 header=p.stdout.readline().decode().strip().split();assert header[0]==h and header[1]=='blob',header
 n=int(header[2]); data=p.stdout.read(n);assert p.stdout.read(1)==b'\n'
 assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==h
 blobs[h]=data
p.stdin.close();assert p.wait()==0
def diff(a,b,p=()):
 if a==b:return []
 if isinstance(a,dict) and isinstance(b,dict):
  out=[]
  for k in sorted(a.keys()|b.keys()):
   if k not in a or k not in b:out.append(p+(k,))
   else:out.extend(diff(a[k],b[k],p+(k,)))
  return out
 return [p]
out=[]; keys=collections.Counter()
for r in rows:
 details=[]
 for f in r['changes']:
  path=f[0]; a=blobs.get(f[3],b'');b=blobs.get(f[4],b'')
  d={'path':path,'old':f[3],'new':f[4]}
  if path.endswith('.json') and a and b:
   paths=diff(json.loads(a),json.loads(b));d['changed_json_paths']=['.'.join(x) for x in paths]
   keys.update((path,x[0] if x else '<root>') for x in paths)
  elif path.endswith('.md') and a and b:
   d['changed_lines']=[x for x in difflib.ndiff(a.decode().splitlines(),b.decode().splitlines()) if x.startswith(('- ','+ '))]
  else:d['other_change']=True
  details.append(d)
 out.append({'ordinal':r['ordinal'],'commit':r['sha'],'title':r['title'],'files':details})
pathlib.Path('heartbeat-field-diffs-20261212.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('candidate count',len(rows),'unique blobs',len(blobs),'seconds',round(time.perf_counter()-t,4));print('top changed keys',keys.most_common(100))
for name in ['STATE.json','LIVE.json','STATUS.md']:
 print('\n',name)
 c=collections.Counter(tuple(f.get('changed_json_paths',[])) for r in out for f in r['files'] if f['path'].endswith(name));print([(len(k),k[:12],v) for k,v in c.most_common(15)])
 if name=='STATUS.md':
  c=collections.Counter(tuple(re.sub(r'2026-[0-9T:.+Z-]+','<TIME>',x) for x in f.get('changed_lines',[])) for r in out for f in r['files'] if f['path'].endswith(name));print([(len(k),k[:4],v) for k,v in c.most_common(8)])

