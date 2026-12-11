import json,gzip,collections,subprocess,re,hashlib,time,pathlib
t=time.perf_counter()
rows=[x for x in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if x['ordinal']>=1758 and x['object_state']=='commit' and x['title'].startswith('Research OS bounded wake NOOP')]
G=['git','--git-dir=repo.git']; Z='0'*40
ids=set(f[4] for r in rows for f in r['changes'] if f[4]!=Z)
p=subprocess.Popen(G+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
blobs={}
for h in sorted(ids):
 p.stdin.write((h+'\n').encode());p.stdin.flush()
 header=p.stdout.readline().decode().strip().split()
 assert header[0]==h and header[1]=='blob',header
 n=int(header[2]); data=p.stdout.read(n);assert p.stdout.read(1)==b'\n'
 assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==h
 blobs[h]=data
p.stdin.close();assert p.wait()==0
groups={}; outputs=[];exceptions=[]
keys={'economic_experiment_authorized','live_trading_authorized','prospective_observation_authorized','real_capital_authorized'}
for r in rows:
 fs=r['changes']; rec={'ordinal':r['ordinal'],'commit':r['sha'],'parents':r['parents'],'title':r['title'],'files':fs}
 reasons=[]
 if len(fs)!=1: reasons.append('not_single_file')
 if len(fs)==1:
  f=fs[0]
  if not re.fullmatch(r'research/research_os/runtime/worker_wakes/[^/]+\.json',f[0]) or f[3]!=Z or not f[5].startswith('A'):reasons.append('not_new_wake_receipt')
  try:d=json.loads(blobs[f[4]])
  except Exception:d={};reasons.append('invalid_json')
  if not isinstance(d,dict):d={};reasons.append('not_dict')
  s=d.get('status'); a=d.get('authority'); q=d.get('queue',{}); pr=d.get('preflight',{})
  if s!=r['title'].split()[4]:reasons.append('status_title_mismatch')
  if type(d.get('hosted_model_calls')) is not int or d.get('hosted_model_calls')!=0:reasons.append('model_calls_not_zero')
  if type(d.get('writes')) is not int or d.get('writes')!=0:reasons.append('writes_not_zero')
  if not isinstance(a,dict) or set(a)!=keys or any(v is not False for v in a.values()):reasons.append('authority_not_exactly_false')
  if any(q.get(k)!=0 for k in ('active_count','claimed_count','ready_count')):reasons.append('queue_nonempty_or_unknown')
  if q.get('task_count')!=q.get('terminal_count'):reasons.append('queue_not_all_terminal')
  if not isinstance(q.get('task_count'),int):reasons.append('queue_total_unknown')
  if pr.get('task_authority') is not None:reasons.append('task_authority_present')
  if pr.get('status')!='PASS':reasons.append('preflight_not_pass')
  if pr.get('control_plane',{}).get('authority')!=a:reasons.append('authority_inconsistent')
  norm={k:v for k,v in d.items() if k not in ('observed_at','input_head')}
  signature=hashlib.sha256(json.dumps(norm,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
  rec.update(blob=f[4],status=s,observed_at=d.get('observed_at'),input_head=d.get('input_head'),release_sha=d.get('release_sha'),state_branch=d.get('state_branch'),queue=q,authority=a,model_calls=d.get('hosted_model_calls'),writes=d.get('writes'),preflight_status=pr.get('status'),signature=signature)
  if not reasons:
   if signature not in groups:groups[signature]={'normalized_payload':norm,'first_ordinal':r['ordinal'],'last_ordinal':r['ordinal'],'count':0,'example_blob':f[4]}
   g=groups[signature];g['count']+=1;g['last_ordinal']=r['ordinal']
 rec['classification']='RECEIPT_ASSERTS_NOOP_NO_ECONOMIC_AUTHORITY' if not reasons else 'REVIEW_REQUIRED'
 rec['exception_reasons']=reasons
 outputs.append(rec)
 if reasons:exceptions.append(rec)
# title token index check: "Research OS bounded wake NOOP_* [skip ci]"
assert len(rows)==len(outputs)
valid=[r for r in outputs if r['classification'].startswith('RECEIPT_ASSERTS')]
summary={'scope':'Historical exact wake receipt contents, not independent runtime observation. One new JSON file per qualifying commit. Normalization excludes observed_at and input_head only. Not a new experiment or a manual per-commit interpretation.','candidate_count':len(rows),'unique_blobs':len(blobs),'qualifying_count':len(valid),'exception_count':len(exceptions),'group_count':len(groups),'status_counts':dict(collections.Counter(r.get('status') for r in valid)),'queue_patterns':[{'queue':json.loads(k),'count':v} for k,v in collections.Counter(json.dumps(r['queue'],sort_keys=True) for r in valid).items()],'unique_release_shas':dict(collections.Counter(r['release_sha'] for r in valid)),'state_branch_counts':dict(collections.Counter(r['state_branch'] for r in valid)),'observed_range':[min(r['observed_at'] for r in valid),max(r['observed_at'] for r in valid)] if valid else None,'unique_observed_times':len(set(r['observed_at'] for r in valid)),'exception_reasons':dict(collections.Counter(s for r in exceptions for s in r['exception_reasons'])),'seconds':round(time.perf_counter()-t,4)}
with gzip.open('local-worker-wake-exact-receipts-20261212.jsonl.gz','wt') as f:
 for r in outputs:f.write(json.dumps(r,ensure_ascii=False,separators=(',',':'))+'\n')
pathlib.Path('local-worker-wake-groups-20261212.json').write_text(json.dumps({'summary':summary,'groups':groups,'exceptions':exceptions},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2));print('example exceptions',[(x['ordinal'],x['exception_reasons']) for x in exceptions[:20]])

