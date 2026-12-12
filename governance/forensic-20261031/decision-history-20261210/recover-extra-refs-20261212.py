import json,gzip,subprocess,hashlib,collections,csv,io,pathlib
G=['git','--git-dir=repo.git']; Z='0'*40
F=json.load(open('frozen_index.json'))
R=[r for r in map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')) if r['object_state']!='commit']
assert len(R)==10
def git(*a):return subprocess.check_output(G+list(a))
def obj(typ,h):
 b=git('cat-file',typ,h);assert hashlib.sha1(typ.encode()+b' '+str(len(b)).encode()+b'\0'+b).hexdigest()==h
 return b
notes={
6795:'Native Git note binds meta-audit to exact final commit; reported 12 historical discussion-batch hash mismatches and limits on prior coverage. No new audit or full history certification.',
6796:'Maintenance workflow on historical default: read-only contents permission, runtime qualification step and explicitly selected bounded operation; existence not proof of actual admin permission, operation, or successful deployment.',
6797:'Historical default README replaced by obsolete-branch notice; documentary redirect removed. No change to code/canonical or proof of default-branch migration.',
6798:'Yahoo 1m MWRD/IWDA probe normalizes closes only; no executable bid/ask or short proof, return code zero if both source series obtained even when common-bar adequacy fails. No positive economic verdict possible by design.',
6799:'Read-only isolated branch push workflow and 14-day artifact retention; publication distinct from run and result.',
6800:'Adds PR trigger targeting project/canonical, not a canonical merge. Two historical exact-head successful runs retrieved; both artifact listings empty at retrieval, historical verdict remains UNKNOWN.',
6801:'Frozen historical sector momentum/volatility runner built, separate 9-sector+SPY strategy universe, 12-1 momentum and 63-day inverse-vol weighting, next-close execution and two fee scenarios; source panel already exposed.',
6802:'One-line reporting correction: synthetic assertion count 16 to 13, no strategy logic change.',
6803:'Exact result artifact: historical indicative negative for frozen MV promotion criterion; both subperiods and alternatives retained; not live PNL or true OOS. Source and arithmetic checked.',
6804:'Read-only hosted workflow pins source hashes, synthetic test, frozen result assertions. Exact run 44967938647 and job 137041084530 success, including step 5; technical replication, not validated alpha.'
}
rows=[]
for r in R:
 i,h=r['ordinal'],r['sha']; b=obj('commit',h); ps=[s.split()[1] for s in b.split(b'\n\n',1)[0].decode().splitlines() if s.startswith('parent ')]
 assert ps==r['parents'].split() and h==F[i-1]['sha']
 args=['diff-tree','--root','-r','--no-commit-id','--raw','--no-abbrev','-z']
 diff=git(*args,*([ps[0],h] if ps else [h])).split(b'\0'); changes=[]
 while diff and diff[0]:
  m=diff.pop(0).decode().split(); p=diff.pop(0).decode(); assert len(m)==5 and m[4][0] in 'AM'
  a,c=m[2:4]; evidence=[]
  for x in (a,c):
   if x!=Z:
    v=obj('blob',x);v.decode('utf-8');evidence.append({'blob':x,'sha256':hashlib.sha256(v).hexdigest(),'bytes':len(v)})
  changes.append({'path':p,'old':a,'new':c,'status':m[4],'verified_blobs':evidence})
 rows.append({'ordinal':i,'commit':h,'parents':ps,'title':r['title'],'files':changes,'observation':notes[i],'financial_impact':'UNKNOWN'})
p='research/economic_pilots/sector_mv_v1.result.json';result_sha=git('rev-parse',R[8]['sha']+':'+p).decode().strip();assert result_sha=='ebc545e1e970c88f7bf0c219e2cdcfe3a009e469'
res=json.loads(obj('blob',result_sha))
source=res['source']; base=res['base_code_head'];assert git('rev-parse',base+':'+source['path']).decode().strip()==source['git_blob_sha']
data=obj('blob',source['git_blob_sha']); meta=obj('blob',source['meta_sha'])
assert git('rev-parse',base+':data/datasets/us_sector_etf_daily.meta.json').decode().strip()==source['meta_sha']
data_sha256=hashlib.sha256(data).hexdigest(); metadata_sha256=hashlib.sha256(meta).hexdigest()
assert data_sha256==source['metadata_sha256']==json.loads(meta)['fingerprint'].removeprefix('sha256:')
assert metadata_sha256!=source['metadata_sha256']
metadata_label_correction={'status':'MISLABELED_DATASET_FINGERPRINT_NOT_METADATA_HASH','declared_metadata_sha256':source['metadata_sha256'],'actual_metadata_bytes_sha256':metadata_sha256,'actual_csv_bytes_sha256':data_sha256,'metadata_fingerprint':json.loads(meta)['fingerprint'],'first_attempt':'FAIL: strict assertion comparing declared field to actual metadata bytes','corrected_test':'PASS: exact source and metadata Git blobs; CSV SHA256 matches declared field and metadata fingerprint','historical_artifact_unchanged':True}
# Source geometry only, no reading numerical price values or new strategy simulation.
by_date=collections.defaultdict(set); n=0
for row in csv.DictReader(io.StringIO(data.decode())):
 d,s=row['date'],row['symbol'];assert s not in by_date[d];by_date[d].add(s);n+=1
sets={tuple(sorted(s)) for s in by_date.values()};assert len(sets)==1 and len(next(iter(sets)))==12
assert n==source['total_rows']==30168 and len(by_date)==source['aligned_sessions']==2514
outcomes={(r['model'],r['fee_bps_one_way']):r for r in res['outcomes']}
assert all(outcomes[p,25]['final_nav']<outcomes[p,10]['final_nav'] for p in ('B0','B1','M','V','MV'))
mv=outcomes['MV',25];b0=outcomes['B0',25]
assert not all(mv[k]>outcomes[p,25][k] for p in ('B0','B1','M','V') for k in ('pre2022_return_pct','post2022_return_pct'))
assert res['checks']['promotion_criterion_pass'] is False
diffs={p:mv['final_nav']-outcomes[p,25]['final_nav'] for p in ('B0','B1','M','V')}
comparisons=[{'policy':p,'absolute_diff_units':abs(res['independent_implementation']['final_nav_25bps'][p]-outcomes[p,25]['final_nav'])} for p in ('B0','B1','M','V','MV')]
assert abs(max(x['absolute_diff_units'] for x in comparisons)-res['independent_implementation']['max_abs_difference_units'])<1e-8
receipt={'summary':{'scope':'Supplementary acquisition and bounded interpretation of 10 frozen extra-ref commits; original cache remains unchanged. Exact commit/parent/blob SHA verified. Source geometry and stored arithmetic checked, not a new backtest or independent execution. Hosted job metadata separately read via GitHub connector.','recovered':10,'primary_acquisition':6804,'individual_total':1902,'disjoint_disposition_total':4253,'remaining':2551,'chronological_frontier':1948,'next':F[1948]},'rows':rows,'sector_pilot':{'result_blob':result_sha,'result_sha256':hashlib.sha256(obj('blob',result_sha)).hexdigest(),'metadata_label_correction':metadata_label_correction,'source_geometry':{'blob':source['git_blob_sha'],'metadata_blob':source['meta_sha'],'source_rows':n,'dates':len(by_date),'source_symbols':list(next(iter(sets))),'strategy_symbols':'SPY + 9 sectors','first':min(by_date),'last':max(by_date)},'retained_result':res,'arithmetic':{'MV_minus_benchmark_25bps':diffs,'MV_relative_to_SPY_percent':(mv['final_nav']/b0['final_nav']-1)*100,'MV_minus_SPY_CAGR_points':mv['cagr_pct']-b0['cagr_pct'],'MV_drawdown_improvement_points':mv['max_drawdown_pct']-b0['max_drawdown_pct'],'cost_monotonic_all_five':True,'promotion_criterion_failed':True,'stored_independent_accounting_differences_recomputed':comparisons},'predeclaration':{'issue':60,'comment':7071680051,'created_at':'2026-11-22T00:38:05Z','updated_at':'2026-11-22T00:38:05Z','scope':'one historical indicative study, no live capital; exposed panel, pseudo-OOS; frozen criterion MV beats B0/B1/M/V in both subperiods at 25bps, volatility/drawdown no worse than B0'},'hosted_run':{'id':44967938647,'head_sha':R[-1]['sha'],'created_at':'2026-11-22T00:42:35Z','event':'push','conclusion':'success','job_id':137041084530,'job_name':'offline-historical-pilot','steps':{'Capture source identities':'success','Compile and test no-lookahead synthetic geometry':'success','Execute frozen historic panel and verify predeclared negative':'success'},'logs_not_retrieved':True}},'etf_pair':{'runs':[{'id':41944362744,'head_sha':R[4]['sha'],'conclusion':'success','artifacts_list_count':0},{'id':41946326758,'head_sha':R[5]['sha'],'conclusion':'success','artifacts_list_count':0}],'status':'UNKNOWN_HISTORICAL_VERDICT','reason':'Exact source code can return success on two retrieved series despite insufficient common bars/currency. OHLCV-only result cannot establish an executable edge. Artifact listings empty; no fresh data acquisition.'}}
pathlib.Path('recovered-extra-ref-commits-20261212.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(receipt['summary'],ensure_ascii=False,indent=2));print('source geometry',receipt['sector_pilot']['source_geometry']);print('arithmetic',receipt['sector_pilot']['arithmetic'])

