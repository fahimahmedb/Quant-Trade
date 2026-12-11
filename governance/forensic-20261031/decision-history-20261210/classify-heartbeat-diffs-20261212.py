import json,gzip,collections,re,datetime,hashlib,pathlib
D=json.load(open('heartbeat-field-diffs-20261212.json'))
state={'integrity','updated_at','scheduler.last_tick.actor','scheduler.last_tick.at','scheduler.metadata_probe.at','usage.cpu_seconds','usage.metadata_bytes','usage.wall_seconds'}
live={'generated_at','scheduler.last_tick_at','state_updated_at','telemetry.generated_at','telemetry.source_head'}
meta_line=re.compile(r'^(?:Dernier cycle attesté : `[^`]+` ; acteur `[^`]+`(?: ; statut tick `IDLE`)?\.|\| (?:CPU mesuré des opérations locales|Durée mesurée des opérations locales|Octets de payload de métadonnées) \| [0-9.]+ \|)$')
for r in D:
 bad=[]
 for f in r['files']:
  path=f['path'];v=f.get('changed_json_paths',[])
  if path=='research/edge_lab/STATE.json': bad += [path+':'+x for x in v if x not in state and not re.fullmatch(r'sources\.[^.]+\.observed_at',x)]
  elif path=='research/edge_lab/LIVE.json':bad += [path+':'+x for x in v if x not in live]
  elif path=='research/edge_lab/STATUS.md':bad += [path+':'+x for x in f.get('changed_lines',[]) if not meta_line.fullmatch(x[2:])]
  else:bad.append(path)
  if f.get('other_change'):bad.append(path+':other_change')
 r['classification']='EXACT_DIFF_METADATA_FIELDS_ONLY' if not bad else 'SUBSTANTIVE_OR_PROJECTION_CHANGE_REVIEW';r['exceptions']=bad
# Positive control: recovered decision/event change must not be reduced to metadata.
assert next(r for r in D if r['ordinal']==1816)['classification'].endswith('REVIEW')
R=list(map(json.loads,gzip.open('local-worker-wake-exact-receipts-20261212.jsonl.gz','rt')))
assert all(r['input_head']==r['parents'].split()[0] and len(r['parents'].split())==1 for r in R)
F=json.load(open('frozen_index.json'))
assert all(F[r['ordinal']-1]['sha']==r['commit'] for r in R+D)
assert len({r['ordinal'] for r in R+D})==len(R)+len(D)
groups=json.load(open('local-worker-wake-groups-20261212.json'))
times=sorted(datetime.datetime.fromisoformat(r['observed_at'].replace('Z','+00:00')) for r in R)
intervals=[(b-a).total_seconds() for a,b in zip(times,times[1:])]
def sha(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
summary={'scope':'Exact frozen historical evidence groups outside contiguous individual frontier; separate tiers. No current runtime or real capital claim.','wake_receipts':groups['summary'],'all_input_heads_equal_first_parent':True,'interval_9_to_11_minutes':sum(540<=d<=660 for d in intervals),'observed_span_hours':(times[-1]-times[0]).total_seconds()/3600,'heartbeat_diff_candidates':len(D),'heartbeat_counts':dict(collections.Counter(r['classification'] for r in D)),'heartbeat_exceptions':[{'ordinal':r['ordinal'],'commit':r['commit'],'fields':r['exceptions']} for r in D if r['exceptions']],'individual_interpreted_prior':1742,'first_parent_and_frozen_index_crosscheck':'PASS','source_raw_sha256':sha('remaining_raw_first_parent.jsonl.gz')}
meta=sum(not r['exceptions'] for r in D)
summary['disjoint_disposition_coverage']=1742+1961+meta
summary['remaining_without_disposition']=6804-summary['disjoint_disposition_coverage']
summary['raw_only_feeds_1507_1757_separately_tracked']=15
pathlib.Path('heartbeat-classification-20261212.json').write_text(json.dumps(D,ensure_ascii=False,indent=2)+'\n')
pathlib.Path('local-repetitive-activity-summary-20261212.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ('heartbeat_exceptions','wake_receipts')},ensure_ascii=False,indent=2));print('exceptions',[(r['ordinal'],r['exceptions'][:2]) for r in D if r['exceptions']])

