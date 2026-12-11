import json,gzip,collections,subprocess,re,hashlib,time,pathlib
t=time.perf_counter()
R=[r for r in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if r['object_state']=='commit' and r['title'].startswith('data: feeds')]
G=['git','--git-dir=repo.git']; Z='0'*40
ids={h for r in R for f in r['changes'] if f[0]=='data/feeds/_runs.jsonl' for h in f[3:5] if h!=Z}
p=subprocess.Popen(G+['cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE); blobs={}
for h in sorted(ids):
 p.stdin.write((h+'\n').encode());p.stdin.flush()
 header=p.stdout.readline().decode().strip().split();assert header[0]==h and header[1]=='blob',header
 n=int(header[2]); data=p.stdout.read(n);assert p.stdout.read(1)==b'\n'
 assert hashlib.sha1(b'blob '+str(n).encode()+b'\0'+data).hexdigest()==h
 blobs[h]=data
p.stdin.close();assert p.wait()==0
out=[]; stats=collections.defaultdict(collections.Counter); status=collections.Counter(); seen=set()
for r in R:
 reasons=[]; raw=r['changes']; rec={'ordinal':r['ordinal'],'commit':r['sha'],'parents':r['parents'],'files':raw,'title':r['title']}
 if not all(f[0].startswith('data/feeds/') and f[0].endswith('.jsonl') for f in raw):reasons.append('NON_JSONL_OR_EVALUATION_PATH')
 runs=[f for f in raw if f[0]=='data/feeds/_runs.jsonl']
 if len(runs)!=1:reasons.append('MISSING_OR_MULTIPLE_RUN_LOG')
 else:
  f=runs[0]; a=blobs.get(f[3],b'');b=blobs[f[4]]
  if not b.startswith(a) or not a.endswith(b'\n'):reasons.append('RUN_LOG_NOT_EXACT_APPEND')
  else:
   try: added=[json.loads(line) for line in b[len(a):].splitlines()]
   except Exception:added=[];reasons.append('RUN_LOG_INVALID_JSON')
   rec['appended_run_receipts']=added
   if len(added)!=1:reasons.append('RUN_COUNT_NOT_ONE')
   for d in added:
    if not isinstance(d,dict) or not isinstance(d.get('report'),dict) or not isinstance(d.get('run_at'),str):reasons.append('RUN_FIELDS_INVALID');continue
    if d['run_at'] in seen:reasons.append('DUPLICATE_RUN_TIMESTAMP')
    seen.add(d['run_at'])
    for source,v in d['report'].items():
     if not isinstance(v,dict) or not isinstance(v.get('status'),str):reasons.append('SOURCE_REPORT_INVALID')
 rec['classification']='COLLECTION_RECEIPT_EXACT_APPEND_AND_DATA_PATHS' if not reasons else 'REVIEW_REQUIRED';rec['exceptions']=reasons
 if not reasons:
  for d in rec['appended_run_receipts']:
   for source,v in d['report'].items():
    status[(source,v['status'])]+=1
    for k in ('duplicate','observation','restatement'):
     if type(v.get(k)) is int:stats[source][k]+=v[k]
 out.append(rec)
valid=[r for r in out if not r['exceptions']]
F=json.load(open('frozen_index.json'))
assert len(R)==246 and len(set(r['ordinal'] for r in out))==246
assert all(F[r['ordinal']-1]['sha']==r['commit'] for r in out)
W=list(map(json.loads,gzip.open('local-worker-wake-exact-receipts-20261212.jsonl.gz','rt')))
H=json.load(open('heartbeat-classification-20261212.json'))
assert not ({r['ordinal'] for r in out}&{r['ordinal'] for r in W+H})
# No overlap with 1742 interpreted rows: all earlier candidates in this local interval are the previously separate raw-only feeds.
I=json.load(open('individual-depth-consolidation-0005-20261212.json'))
assert all(r['ordinal']>1757 or any(x['ordinal']==r['ordinal'] and x['evidence_tier']=='RAW_ASSOCIATIONS_ONLY' for x in I['rows']) for r in out)
summary={'scope':'First-parent exact path changes and original appended run receipt contents. Other JSONL data file content not opened. Receipt counts are reported collection counts, not unique observations, real executions, market returns or PNL. Non-JSONL/evaluation path and any nonappend or invalid receipt are held out.','candidate_count':len(out),'qualified_count':len(valid),'exception_count':len(out)-len(valid),'verified_run_log_blobs':len(blobs),'reported_source_counts':{k:dict(v) for k,v in stats.items()},'reported_status_counts':[{'source':a,'status':b,'count':c} for (a,b),c in status.items()],'seconds':round(time.perf_counter()-t,4),'prior_disjoint_disposition_coverage':3828,'updated_disjoint_disposition_coverage':3828+len(valid),'remaining_without_disposition':6804-3828-len(valid),'exceptions':[{'ordinal':r['ordinal'],'commit':r['commit'],'reasons':r['exceptions']} for r in out if r['exceptions']]}
pathlib.Path('feed-receipt-classification-20261212.json').write_text(json.dumps({'summary':summary,'rows':out},ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))

