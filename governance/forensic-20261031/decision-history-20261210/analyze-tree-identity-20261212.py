import json,gzip,collections,subprocess,re,hashlib,time,pathlib
G=['git','--git-dir=repo.git'];R=[r for r in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if r['object_state']=='commit' and not r['changes']]
F=json.load(open('frozen_index.json'))
assert len(R)==20
out=[]
for r in R:
 sha=r['sha'];data=subprocess.check_output(G+['cat-file','commit',sha]);assert hashlib.sha1(b'commit '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha
 header=data.split(b'\n\n',1)[0].decode().splitlines();tree=next(x.split()[1] for x in header if x.startswith('tree '));parents=[x.split()[1] for x in header if x.startswith('parent ')];assert parents==r['parents'].split()
 parent_tree=subprocess.check_output(G+['rev-parse',parents[0]+'^{tree}']).decode().strip();assert tree==parent_tree
 assert F[r['ordinal']-1]['sha']==sha
 out.append({'ordinal':r['ordinal'],'commit':sha,'title':r['title'],'tree':tree,'first_parent_tree':parent_tree,'parents':parents,'classification':'TREE_IDENTICAL_ARCHIVAL_MERGE' if len(parents)>1 else 'TREE_IDENTICAL_SINGLE_PARENT','scope':'No change to first-parent tree. Merge adds ancestry links, not code integration. Single parent empty commit may trigger CI; run outcome unknown.'})
r=next(r for r in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if r['ordinal']==1523)
records={}
for f in r['changes']:
 if f[0] in ('data/feeds/_last_probe.json','data/feeds/eval/h001_shadow_direct.json'):
  d=[]
  for h in f[3:5]:
   raw=subprocess.check_output(G+['cat-file','blob',h]);assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==h
   d.append(json.loads(raw))
  records[f[0]]={'old':f[3],'new':f[4],'before':d[0],'after':d[1]}
evalr=records['data/feeds/eval/h001_shadow_direct.json']
assert {k:v for k,v in evalr['before'].items() if k!='evaluated_at'}=={k:v for k,v in evalr['after'].items() if k!='evaluated_at'}
assert evalr['after']['engagements']==evalr['after']['matches_with_clv']==0 and evalr['after']['mean_net_clv'] is None and evalr['after']['economics']['settled_engagements']==0
feed=json.load(open('feed-receipt-classification-20261212.json'))
assert feed['summary']['qualified_count']==245 and feed['summary']['exceptions'][0]['ordinal']==1523
assert not ({r['ordinal'] for r in out}&{r['ordinal'] for r in feed['rows']})
assert all(r['ordinal']>=1758 for r in out)
W=list(map(json.loads,gzip.open('local-worker-wake-exact-receipts-20261212.jsonl.gz','rt')))
H=json.load(open('heartbeat-classification-20261212.json'))
assert not ({r['ordinal'] for r in out}&{r['ordinal'] for r in W+H})
summary={'tree_identity_count':20,'tree_identity_categories':dict(collections.Counter(r['classification'] for r in out)),'additional_parent_links':sum(len(r['parents'])-1 for r in out),'c0_tip_ancestry_preservation_ordinals':[r['ordinal'] for r in out if '13721384fe5b94b0136fb4548192e05d5e34e605' in r['parents'][1:]],'feed_receipt_classification_count':245,'feed_exception_individual_interpretation':1,'new_individual_total':1743,'total_disjoint_dispositions':4094,'remaining_without_disposition':2710}
receipt={'summary':summary,'tree_identity_rows':out,'feed_exception':{'ordinal':1523,'commit':r['sha'],'title':r['title'],'records':records,'observation':'H001 evaluation differs only evaluated_at. No engagements, no CLV estimate, decision-test not delivered. Source status claims unchanged except timings and FRED count 11271 to 11274. No economic evidence and no claim data sources currently available. Raw remaining feed file changes not independently interpreted.','evidence_tier':'EXACT_EVALUATION_AND_PROBE_BLOB_INTERPRETATION','other_paths':r['changes']}}
pathlib.Path('tree-identity-and-feed-exception-20261212.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,indent=2))

