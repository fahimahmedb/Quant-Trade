import json,csv,io,subprocess,re,collections,pathlib,hashlib,time
t=time.perf_counter();G=['git','--git-dir=repo.git'];matrix='91e90639953d5d87c8e48725dc03dd9595e260bb';M='255136feeb585bf4bb2358c3e7919ce00ee8c3cc';C='8a7ee84a8e74f23f269e0a1a3d22f785f68fb415'
P='56609d652c32c5d52117d4b0d26c023e92e54c66'
raw=subprocess.check_output(G+['cat-file','blob',matrix]);assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==matrix
rows=list(csv.DictReader(io.StringIO(raw.decode())))
def git(*x):return subprocess.check_output(G+list(x))
def tree(ref):
 out={}
 for row in git('ls-tree','-r','-z',ref).split(b'\0'):
  if row:
   info,path=row.split(b'\t',1);mode,typ,sha=info.decode().split();out[path.decode(errors='surrogateescape')]=(mode,typ,sha)
 return out
def scope(p):
 # Explicit repository code/test/config surfaces, excluding stored datasets, reports, vendor and generated caches.
 if any(x in p.split('/') for x in ('node_modules','vendor','.venv','__pycache__','dist','build','.git')):return None
 if p.startswith('tests/') or re.search(r'(^|/)test_[^/]+\.py$',p) or re.search(r'(^|/)test[^/]*\.(js|ts)$',p):return 'test'
 if p.startswith('.github/workflows/') and p.endswith(('.yml','.yaml')):return 'workflow'
 if p.startswith(('src/','scripts/','deploy/','research/','app/','web/')) and p.endswith(('.py','.js','.ts','.tsx','.sh','.service','.timer')):return 'implementation'
 return None
mt=tree(M);ct=tree(C);cblobs={x[2] for x in ct.values()};mblobs={x[2] for x in mt.values()}
out=[];allpaths={}
for r in rows:
 if r['MIGRATION_COMMIT']!=M or not r['TEST_RESULT'].startswith('PASS_EXACT_CANONICAL_REPLACEMENT'):continue
 tip=r['TIP_SHA']; bases=git('merge-base','--all',M,tip).decode().splitlines();assert len(bases)==1
 base=bases[0];assert subprocess.call(G+['merge-base','--is-ancestor',tip,P],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)==0
 if base==tip: changed=[]
 else:
  bt=tree(base);tt=tree(tip); changed=[]
  for p in sorted(bt.keys()|tt.keys()):
   a,b=bt.get(p),tt.get(p);s=scope(p)
   if not s or a==b:continue
   m,c=mt.get(p),ct.get(p)
   def state(v,blobset):
    if v==b:return 'EXACT_TIP_PATH'
    if b is not None and b[2] in blobset:return 'EXACT_TIP_BLOB_ELSEWHERE'
    if v==a:return 'UNCHANGED_FROM_MERGE_BASE' if a else 'ABSENT_NEW_BRANCH_PATH'
    if v is None:return 'ABSENT_OTHER'
    return 'DIVERGENT_OTHER_VERSION'
   item={'path':p,'surface':s,'merge_base_entry':a,'branch_tip_entry':b,'migration_entry':m,'current_entry':c,'migration_state':state(m,mblobs),'current_state':state(c,cblobs)}
   changed.append(item)
   if b is not None and s in ('test','implementation') and item['migration_state'] in ('ABSENT_NEW_BRANCH_PATH','UNCHANGED_FROM_MERGE_BASE') and item['current_state'] in ('ABSENT_NEW_BRANCH_PATH','UNCHANGED_FROM_MERGE_BASE'):
    allpaths.setdefault((p,b[2]),[]).append(r['BRANCH'])
 count=collections.Counter((x['surface'],x['migration_state'],x['current_state']) for x in changed)
 out.append({'branch':r['BRANCH'],'tip':tip,'merge_base':base,'tip_reachable_from_project':True,'tip_ancestor_of_named_replacement':base==tip,'historical_test_result':r['TEST_RESULT'],'surface_counts':[{'surface':a,'migration_state':b,'current_state':c,'count':n} for (a,b,c),n in count.items()],'changed_paths':changed})
summary={'scope':'Exact branch-tip vs unique merge base, named replacement and current code tree. Limited path filter. Not functional equivalence; old tips may be superseded, irrelevant or intentionally excluded. Missing byte identity is a candidate only; current consumer or test required for material loss. No repair or test execution.','matrix_blob':matrix,'replacement':M,'current_code':C,'project':P,'branches':len(out),'tip_ancestor_of_replacement':sum(x['tip_ancestor_of_named_replacement'] for x in out),'branch_path_associations':sum(len(x['changed_paths']) for x in out),'candidate_unique_path_blob_pairs':len(allpaths),'seconds':round(time.perf_counter()-t,4)}
pathlib.Path('canonical-replacement-exact-path-comparison-20261212.json').write_text(json.dumps({'summary':summary,'branches':out,'unchanged_or_absent_candidate_paths':[{'path':p,'tip_blob':sha,'branches':b} for (p,sha),b in allpaths.items()]},ensure_ascii=True,indent=2)+'\n')
print(json.dumps(summary,indent=2)); 
for x in out:
 c=collections.Counter(y['current_state'] for y in x['changed_paths']);print(x['branch'],len(x['changed_paths']),dict(c))
print('test candidates',[(p,sha[:8],b) for (p,sha),b in allpaths.items() if scope(p)=='test' and not p.startswith('research/forensic/')][:70])

