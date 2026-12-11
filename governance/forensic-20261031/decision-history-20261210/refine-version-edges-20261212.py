import json,gzip,subprocess,collections,hashlib,time
from pathlib import Path
t=time.perf_counter(); G=['git','--git-dir=repo.git']
raw=list(map(json.loads,gzip.open('remaining_raw_first_parent.jsonl.gz','rt')))
objects={r['ordinal']:r for r in raw if r['object_state']=='commit'}
# All local frozen objects are explicit heads; rev-list reverse topological order ensures parents precede children.
cmd=G+['rev-list','--topo-order','--reverse','--parents','--stdin']
proc=subprocess.run(cmd,input='\n'.join(r['sha'] for r in objects.values())+'\n',text=True,capture_output=True,check=True)
graph=[line.split() for line in proc.stdout.splitlines()]
ix={row[0]:i for i,row in enumerate(graph)}
anc={}; fp={}
for row in graph:
    sha,*ps=row
    assert all(p in anc for p in ps),(sha,ps)
    a=1<<ix[sha]
    for p in ps:a|=anc[p]
    anc[sha]=a
    fp[sha]=(1<<ix[sha])|(fp[ps[0]] if ps else 0)
counts=collections.Counter(); examples={}
p=Path('local-exact-version-edges-20261212.jsonl.gz')
with gzip.open(p,'rt') as h,gzip.open('local-ancestry-qualified-version-edges-20261212.jsonl.gz','wt') as out:
    for l in h:
        r=json.loads(l);target=objects[r['target_ordinal']]
        parents=target['parents'].split()
        assert parents and parents[0] in anc
        par=parents[0]; eligible=[]; direct=[]
        for i in r['source_ordinals']:
            s=objects[i]['sha']; mask=1<<ix[s]
            if anc[par]&mask:eligible.append(i)
            if fp[par]&mask:direct.append(i)
        maximal=[i for i in eligible if not any(i!=j and anc[objects[j]['sha']]&(1<<ix[objects[i]['sha']]) for j in eligible)]
        typ='NO_ANCESTOR_MATCH' if not eligible else 'UNIQUE_MAXIMAL_ANCESTOR' if len(maximal)==1 else 'MULTIPLE_INCOMPARABLE_ANCESTORS'
        counts[typ]+=1
        counts['WITH_FIRST_PARENT_MATCH']+=bool(direct)
        r.update(target_commit=target['sha'],target_first_parent=par,ancestor_source_ordinals=eligible,first_parent_lineage_source_ordinals=direct,maximal_ancestor_source_ordinals=maximal,ancestry_status=typ,meaning='Version preimage and graph ancestry only; not evidence of human decision or economic causal effect.')
        out.write(json.dumps(r,ensure_ascii=False)+'\n')
        examples.setdefault(typ,dict(path=r['path'],target=r['target_ordinal'],sources=r['source_ordinals'],maximal=maximal))
summary=dict(graph_commits=len(graph),local_frozen_objects=len(objects),counts=dict(counts),examples=examples,seconds=round(time.perf_counter()-t,4),source_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),output_sha256=hashlib.sha256(Path('local-ancestry-qualified-version-edges-20261212.jsonl.gz').read_bytes()).hexdigest(),method='Explicit SHA heads + reverse topological git rev-list + exact ancestor bitsets and first-parent bitsets. No causality inferred. Candidates outside the cache or 10 missing objects not resolved.')
Path('local-ancestry-summary-20261212.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
