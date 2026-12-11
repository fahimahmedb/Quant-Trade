import json,gzip,subprocess,re,hashlib,collections,csv,time,os
from pathlib import Path
t=time.perf_counter()
G=['git','--git-dir=repo.git']; zero='0'*40
def dump(p,d): Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
def loadgz(p): return list(map(json.loads,gzip.open(p,'rt')))
raw=loadgz('remaining_raw_first_parent.jsonl.gz')
texts={x['ordinal']:x for x in loadgz('remaining_text_evidence.jsonl.gz')}
frozen=json.load(open('frozen_index.json'))
assert len(raw)==len(texts)==5298
assert all(x['ordinal']==1507+i and x['sha']==frozen[x['ordinal']-1]['sha']==texts[x['ordinal']]['sha'] for i,x in enumerate(raw))
# Paths and literal signals route reviews; never infer a verdict from a filename or keyword.
def route(r,tr):
    if r['object_state']!='commit': return 'MISSING_OBJECT'
    paths=[c[0] for c in r.get('changes') or []]
    if not paths:return 'NO_FIRST_PARENT_CHANGE'
    if all(re.search(r'(?i)(^|/)(feeds?|snapshots?)(/|$)|^data/|^feeds/',p) for p in paths):return 'DATA_ONLY_CANDIDATE'
    title=r.get('title','')
    if any(re.search(r'(?i)(?:result|findings|verdict|backtest|replication|economic.screen|summary|decision)[^/]*\.json$',p) and p.startswith('research/') and not re.search(r'/runtime/|/receipts/|/tests/|/simulations/|/vertical_depth/|/live_lab_ux/|/platform_probes/|/weather_forward/v4/a2_operation/|/events/|/architecture/|/contracts/',p) for p in paths):return 'STRUCTURED_RESULT_REVIEW'
    if re.search(r'(?i)C0|GIGA.Q|scientific.adjudication|negative.memory|negative.knowledge',title) or any('scientific_adjudication' in p for p in paths):return 'SCIENTIFIC_CONTINUITY'
    if re.search(r'(?i)kill|reject|negative|falsif|inconclusive|underpower|backtest|sharpe|economic|profit|pnl|edge.validat',title):return 'ECONOMIC_OR_SCIENTIFIC_CLAIM'
    if re.search(r'(?i)activat|deploy|rollback|rebind|migration|runtime|oracle|timer|continuity',title):return 'RUNTIME_OR_INTEGRATION'
    if re.search(r'(?i)repair|fix|audit|qualif|test|challenge|adversar|non.regression',title):return 'QUALIFICATION_OR_REPAIR'
    if all(p.endswith(('.md','.json','.csv','.txt')) and not p.startswith('src/') for p in paths):return 'DOCUMENT_OR_STATE'
    return 'OTHER_CODE_OR_MIXED'
routes=collections.Counter(); result_assoc=collections.defaultdict(list); fields=['ordinal','sha','parent_count','route','evidence_state','file_count','text_diff_count','literal_signal_files','candidate_path','candidate_blob','status']
with open('local-decision-routing-20261212.csv','w',newline='') as h:
    w=csv.DictWriter(h,fieldnames=fields);w.writeheader()
    for r in raw:
        tr=texts[r['ordinal']]; paths=r.get('changes') or []; fs=tr.get('files') or []; signals=[f for f in fs if f.get('decision_signal')]
        cat=route(r,tr);routes[cat]+=1
        c=signals[0] if signals else next((f for f in fs if f.get('state')=='TEXT_DIFF'),{})
        w.writerow(dict(ordinal=r['ordinal'],sha=r['sha'],parent_count=len(r['parents'].split()),route=cat,evidence_state=tr['state'],file_count=len(paths),text_diff_count=tr.get('file_counts',{}).get('TEXT_DIFF',0),literal_signal_files=len(signals),candidate_path=c.get('path',''),candidate_blob=c.get('new',''),status='ROUTED_NOT_INDIVIDUALLY_ADJUDICATED'))
        for p,om,nm,o,n,s in paths:
            if re.search(r'(?i)(?:result|findings|verdict|backtest|replication|economic.screen|summary|decision)[^/]*\.json$',p) and p.startswith('research/') and not re.search(r'/runtime/|/receipts/|/tests/|/simulations/|/vertical_depth/|/live_lab_ux/|/platform_probes/|/weather_forward/v4/a2_operation/|/events/|/architecture/',p) and n!=zero:
                result_assoc[n].append(dict(ordinal=r['ordinal'],commit=r['sha'],path=p))
# Exact structural fields; distinguish metadata and protocol from actual result records.
records=[]
keys=['experiment_id','trial_id','study_id','candidate_id','protocol_id','stage','decision','typed_verdict','economic_verdict','result_status','status','classification_scope','claim_ceiling','evidence_level','economic_test_count','economic_attempt_count','infrastructure_attempt_count','economics_computed','economic_test_completed','economic_payoffs_computed','economic_look_opened','economic_outcome_accessed','outcome_accessed','outcome_access','edge_validated','decision_eligible','real_orders','real_capital_authorized','live_trading_authorized','economic_result','observations','reason','decision_reason','first_broken_transition','code_vs_market_boundary','count_executed_assertions','all_pass','registered_lineage_status','not_prospective_OOS','versioned_PIT_inputs_NOT_PROVEN','adequacy_passed','economic_interpretation']
for sha,assoc in sorted(result_assoc.items(),key=lambda x:x[1][0]['ordinal']):
    b=subprocess.check_output(G+['cat-file','blob',sha]); assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==sha
    d=json.loads(b); assert isinstance(d,dict)
    p=assoc[0]['path']
    typ='SCHEMA_OR_PROTOCOL' if re.search(r'(?i)schema|frozen-economic-screen',p) else 'RESULT_METADATA' if p.endswith('.meta.json') else 'STRUCTURAL_STUDY' if 'count_executed_assertions' in d else 'REPORTED_RESULT_OR_DECISION'
    values={k:d[k] for k in keys if k in d and len(json.dumps(d[k]))<=2500}
    records.append(dict(blob=sha,sha256=hashlib.sha256(b).hexdigest(),type=typ,associations=assoc,fields=values,top_level_keys=list(d),realized_pnl='UNKNOWN'))
assert len(records)==len(result_assoc)
assert len({r['blob'] for r in records})==len(records)
dump('local-economic-result-register-20261212.json',dict(schema='quant.history.structured-result-register/v1',scope='Filename-filtered historical result candidates, first-parent cache ordinals 1507–6804 only; does not claim exhaustive trial inventory. Exact original fields, no new market run.',unique_blobs=len(records),associations=sum(len(r['associations']) for r in records),records=records))
# Check exact artifact version chains without assuming chronology implies causality.
pairs=collections.defaultdict(list)
for r in raw:
    for p,om,nm,o,n,s in r.get('changes') or []:
        if n!=zero: pairs[(p,n)].append(r['ordinal'])
edges=0; linked_rows=set(); ambiguous=0
with gzip.open('local-exact-version-edges-20261212.jsonl.gz','wt') as h:
    for r in raw:
        for p,om,nm,o,n,s in r.get('changes') or []:
            if o==zero:continue
            sources=[i for i in pairs.get((p,o),[]) if i<r['ordinal']]
            if not sources:continue
            edges+=1; linked_rows.add(r['ordinal']);ambiguous+=len(sources)>1
            h.write(json.dumps(dict(path=p,before_blob=o,after_blob=n,target_ordinal=r['ordinal'],source_ordinals=sources,relation='SAME_PATH_EXACT_PREIMAGE_CANDIDATES_NOT_CAUSAL_PROOF'),ensure_ascii=False)+'\n')
summary=dict(schema='quant.history.local-routing/v1',rows=len(raw),routes=dict(routes),exact_version_link_records=edges,linked_target_commits=len(linked_rows),ambiguous_multi_source_edges=ambiguous,result_candidates=len(records),result_associations=sum(len(r['associations']) for r in records),elapsed_seconds=round(time.perf_counter()-t,4),semantic_prefix_unchanged=1346,source_raw_sha256=hashlib.sha256(Path('remaining_raw_first_parent.jsonl.gz').read_bytes()).hexdigest(),source_text_sha256=hashlib.sha256(Path('remaining_text_evidence.jsonl.gz').read_bytes()).hexdigest(),files={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in ['decision-routing-20261212.py','local-decision-routing-20261212.csv','local-economic-result-register-20261212.json','local-exact-version-edges-20261212.jsonl.gz']},limits='Routing, structured field extraction and exact version links are mechanical. All row decisions require evidence review; no change to individual interpreted prefix. Same-path blob matches not causal proof. Missing objects remain missing.')
dump('local-routing-summary-20261212.json',summary)
print(json.dumps(summary,ensure_ascii=False,indent=2))
