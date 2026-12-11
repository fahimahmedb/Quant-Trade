import json,gzip,subprocess,hashlib,collections,pathlib,time
t=time.perf_counter();G=['git','--git-dir=repo.git']; Z='0'*40
F=json.load(open('frozen_index.json'))
R=[r for r in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if r['object_state']=='commit' and r['ordinal']>=1758]
path='research/edge_lab/STATE.json'
A=[(r,f) for r in R for f in r['changes'] if f[0]==path]
ids={h for r,f in A for h in f[3:5] if h!=Z}
p=subprocess.Popen(G+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE); blobs={}
for h in sorted(ids):
 p.stdin.write((h+'\n').encode());p.stdin.flush()
 header=p.stdout.readline().decode().split();assert header[0]==h and header[1]=='blob',header
 n=int(header[2]); data=p.stdout.read(n);assert p.stdout.read(1)==b'\n'
 assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==h
 blobs[h]=json.loads(data)
p.stdin.close();assert p.wait()==0
out=[];events={};conflicts=[];exceptions=[]
for r,f in A:
 assert F[r['ordinal']-1]['sha']==r['sha']
 a,b=[blobs.get(h,{}) for h in f[3:5]]
 e,n=a.get('events',[]),b.get('events',[])
 append=isinstance(e,list) and isinstance(n,list) and n[:len(e)]==e
 row={'ordinal':r['ordinal'],'commit':r['sha'],'old':f[3],'new':f[4],'title':r['title'],'changed_keys':sorted(k for k in a.keys()|b.keys() if a.get(k)!=b.get(k)),'append_only_events':append,'events_added':[],'event_counts_before_after':[len(e),len(n)]}
 if append:
  for v in n[len(e):]:
   h=v.get('hash')
   if not isinstance(h,str):exceptions.append({'ordinal':r['ordinal'],'reason':'missing_event_hash'});continue
   if h in events and events[h]['event']!=v:conflicts.append(h)
   if h not in events:events[h]={'event':v,'associations':[]}
   events[h]['associations'].append({'ordinal':r['ordinal'],'commit':r['sha']})
   row['events_added'].append(h)
 else:exceptions.append({'ordinal':r['ordinal'],'reason':'nonappend_or_schema_change','before':len(e),'after':len(n)})
 out.append(row)
assert not conflicts,conflicts
types=collections.Counter(x['event'].get('kind') for x in events.values())
economic=[]
for h,x in events.items():
 v=x['event'];k=v.get('kind')
 if k in ('LOOK_RESERVED_SPENT','EXECUTION_STARTED','EXECUTION_RECEIPT'):
  economic.append({'hash':h,**x})
summary={'scope':'Exact first-parent STATE.json object comparisons, event hashes as stored (not claimed independently validated hash-chain). Unique event by hash and content; event declarations not independent runtime proof. No economic trial rerun.','commit_associations':len(A),'unique_state_blobs':len(blobs),'append_compatible':sum(r['append_only_events'] for r in out),'nonappend_exceptions':exceptions,'unique_appended_events':len(events),'event_types':dict(types),'economic_event_count':len(economic),'seconds':round(time.perf_counter()-t,4)}
pathlib.Path('edge-ledger-exact-events-20261212.json').write_text(json.dumps({'summary':summary,'rows':out,'events':events},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
for x in economic:
 v=x['event'];print(x['associations'][0]['ordinal'],v['kind'],json.dumps(v.get('payload'),ensure_ascii=False)[:1200])
