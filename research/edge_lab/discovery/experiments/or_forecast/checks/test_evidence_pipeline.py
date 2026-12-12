"""Synthetic only, end-to-end reuse of the canonical receipt store.
No market data, no live capture, no admission or claims of historical availability.
The injected timestamps are simulated; in real operation a trusted capture
path must actually establish them rather than let a caller backdate a receipt.
"""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import tempfile, hashlib, math, json, copy
import numpy as np
from quant.dataplane.evidence import EvidenceStore, ValidationOutcome, EvidenceCorruptionError
from research.research_os.expansion.source_qualification import qualify_source_route
from research.edge_lab.discovery.experiments.or_forecast.direction import p_features, terminal_log_return, direction_forecast
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast
from research.edge_lab.discovery.experiments.or_forecast.excursion import excursion_label, calibrate_excursion, forecast_excursion
from research.edge_lab.discovery.experiments.or_forecast.scoring import score_common_origins
from research.edge_lab.discovery.experiments.or_forecast.checks.fixture_transform import transform as pure_transform

base=datetime(2020,1,1,20,tzinfo=timezone.utc)
def enc(x): return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
def dt(s): return datetime.fromisoformat(s)
def at(i): return base+timedelta(days=i)
def stamp(i,minutes=5): return at(i)+timedelta(minutes=minutes)
uri="fixture://OR/price-v1"
route={"route_id":"OR-SYNTH-QA","source_class":"SYNTHETIC_FIXTURE","transport":"OFFLINE_CAPTURE",
       "locator":uri,"permission_state":"FIXTURE_ONLY","pit_mode":"VERSIONED_SNAPSHOT",
       "revision_policy":"PIN_CAPTURE_HASH","survivorship_policy":"PRESERVE_ALL_CAPTURED_VERSIONS",
       "timezone":"UTC","availability_start":base.isoformat(),"contains_outcome":False,
       "content_scope":"SYNTHETIC_DESIGN_METADATA_ONLY"}
count=0
def check(label,cond):
    global count
    assert cond,label
    count+=1; print("PASS",label)
def reject(label,fn,errors=(ValueError,)):
    global count
    try:fn()
    except errors as e:
        count+=1;print("PASS",label,":",str(e));return
    raise AssertionError("accepted "+label)
def validate_fixture(raw):
    obj=json.loads(raw)
    if set(obj)!={"instrument","source","bars"} or obj["instrument"]!="SYNTH" or obj["source"]!="fixture-v1":
        return ValidationOutcome("INVALID",errors=("IDENTITY",))
    bars=obj["bars"]
    for row in bars:
        if set(row)!={"close_at","open","high","low","close"}:
            return ValidationOutcome("INVALID",errors=("SCHEMA",))
        if not all(math.isfinite(row[k]) and row[k]>0 for k in ("open","high","low","close")):
            return ValidationOutcome("INVALID",errors=("PRICE",))
        if not row["low"]<=min(row["open"],row["close"])<=max(row["open"],row["close"])<=row["high"]:
            return ValidationOutcome("INVALID",errors=("GEOMETRY",))
        if dt(row["close_at"]).utcoffset() is None:
            return ValidationOutcome("INVALID",errors=("CLOCK",))
    return ValidationOutcome("VALID",{"instrument":"SYNTH","source":"fixture-v1","n":len(bars)})
def capture(store,bars,when):
    # Synthetic simulated acquisition, NOT actual historical receipt.
    receipt=store.put_bytes(enc({"instrument":"SYNTH","source":"fixture-v1","bars":bars}),
        source_uri=uri,source_type="synthetic_fixture",media_type="application/json",
        retrieved_at=when.isoformat())
    v=store.validate_object(receipt.sha256,parser_name="or-fixture",parser_version="1",
                            validator=validate_fixture,validated_at=when.isoformat())
    return receipt,v
def read_at(store,receipt_id,raw_hash,validation_id,origin,expected_n,expected_route=route):
    # Use canonical route qualifier for metadata and canonical raw store replay.
    q=qualify_source_route(expected_route,freeze_time=origin.isoformat())
    if q["status"]!="PASS" or q["canonical_route"]["permission_state"]!="FIXTURE_ONLY":
        raise ValueError("fixture route not qualified")
    receipts=[r for r in store.receipts(raw_hash) if r.receipt_id==receipt_id]
    if len(receipts)!=1:
        raise ValueError("missing exact capture receipt")
    receipt=receipts[0]
    if receipt.source_uri!=expected_route["locator"] or receipt.source_type!="synthetic_fixture":
        raise ValueError("receipt route mismatch")
    if dt(receipt.retrieved_at)>=origin:
        raise ValueError("capture not strictly before decision")
    v=store.verified_validation(validation_id,parser_name="or-fixture",parser_version="1",validator=validate_fixture)
    if v.raw_sha256!=raw_hash or v.validation_status!="VALID" or dt(v.validated_at)>=origin:
        raise ValueError("validation unavailable or wrong object")
    rows=json.loads(store.get_bytes(raw_hash))["bars"]
    # Independent calendar fixture; not inferred from supplied rows.
    if [dt(x["close_at"]) for x in rows]!=[at(i) for i in range(expected_n)]:
        raise ValueError("calendar mismatch")
    if any(dt(x["close_at"])>dt(receipt.retrieved_at) for x in rows):
        raise ValueError("bar after capture")
    return rows,dt(receipt.retrieved_at)
def from_refs(store,ref,origin,n):
    r,v=ref
    return read_at(store,r.receipt_id,r.sha256,v.validation_id,origin,n)

rng=np.random.default_rng(20261212);N=540
cl=100*np.exp(np.cumsum(rng.normal(.0001,.01,N)))
op=np.r_[100,cl[:-1]]*np.exp(rng.normal(0,.001,N))
hi=np.maximum(cl,op)*np.exp(np.abs(rng.normal(.004,.001,N)))
lo=np.minimum(cl,op)*np.exp(-np.abs(rng.normal(.004,.001,N)))
bars=[dict(close_at=at(i).isoformat(),open=float(op[i]),high=float(hi[i]),low=float(lo[i]),close=float(cl[i])) for i in range(N)]
pkey=dict(instrument="SYNTH",source="fixture-v1",session="fixture-5",model="P-ridge-lambda1",horizon=5,target="OPEN_TO_CLOSE_LOG")
qkey=dict(instrument="SYNTH",source="fixture-v1",session="fixture-5",model="EWMA-fixed-fit-v1",horizon=5,target="LONG_ADVERSE",variance_unit="decimal_squared")
skey=dict(instrument="SYNTH",source="fixture-v1",session="fixture-5",horizon=5,direction_target="OPEN_TO_CLOSE_LOG",variance_target="CLOSE_TO_CLOSE_SUM_SQUARED",excursion_target="LONG_ADVERSE")
fit_n=387;fit_at=stamp(fit_n-1,10)
with tempfile.TemporaryDirectory(prefix="or-evidence-fixture-",dir=Path.cwd()) as temp:
    store=EvidenceStore(Path(temp))
    fit_ref=capture(store,bars[:fit_n],stamp(fit_n-1))
    fit_rows,fit_receipt=from_refs(store,fit_ref,fit_at,fit_n)
    check("exact training snapshot read and replayed",len(fit_rows)==fit_n)
    # This is explicitly a synthetic retrospective training replay, not prior
    # actual issued forecasts. Its inputs/labels come from fit snapshot only.
    training=[]
    for i in range(61,386,5):
        h=fit_rows[:i]; times=[dt(x["close_at"]) for x in h]; receipts=[t+timedelta(minutes=5) for t in times]
        p=p_features([x["close"] for x in h],close_at=times,received_at=receipts,
                     expected_close=[at(j) for j in range(i)],origin=stamp(i-1,10))
        training.append(dict(key=dict(pkey),features_available_at=stamp(i-1),origin=stamp(i-1,10),
                         entry_at=at(i)-timedelta(hours=8),label_end=at(i+4),label_received_at=stamp(i+4),
                         P=p,y=terminal_log_return(fit_rows[i]["open"],fit_rows[i+4]["close"])))
    check("all 65 synthetic direction training labels available at fit",len(training)==65 and all(r["label_received_at"]<fit_at for r in training))
    def predict(n,cur_ref,*,actual_origin):
        current,receipt=from_refs(store,cur_ref,actual_origin,n)
        if current[:fit_n]!=fit_rows:
            raise ValueError("fit snapshot prefix revised")
        times=[dt(x["close_at"]) for x in current]
        # Fit data and eval bars have distinct pinned capture times.
        received=[fit_receipt]*fit_n+[receipt]*(n-fit_n)
        # For current inference direction inputs all available; earlier historical
        # features in training are simulated replay only.
        price=np.array([x["close"] for x in current])
        ret=np.diff(np.log(price))
        var=np.array([math.log(x["high"]/x["low"])**2/(4*math.log(2)) for x in current[1:]])
        d=direction_forecast(training,pkey,fit_at=fit_at,origin=actual_origin,close=price,
            close_at=times,received_at=received,expected_close=[at(j) for j in range(n)])
        v=causal_prefix_forecast(ret,var,close_at=times[1:],received_at=received[1:],
            expected_close=[at(j) for j in range(1,n)],fit_at=fit_at,origin=actual_origin,train_n=fit_n-1,
            horizon=5,return_unit="decimal",variance_unit="decimal_squared",models=("EWMA",),return_targets=True)
        return {"predicted_log_return":d["predicted_log_return"],"variance":v["conditional_variance"]["EWMA"].tolist(),
                "raw_second_moment":v["raw_second_moment"]["EWMA"].tolist(),
                "fit_identity":d["fit_identity"]}
    # Each calibration forecast is generated from its own available prefix,
    # then its synthetic label is opened from a later receipt.
    calibration=[]; calibration_lineage=[]
    for n in range(390,510,6):
        origin=stamp(n-1,10); current_ref=capture(store,bars[:n],stamp(n-1))
        pred=predict(n,current_ref,actual_origin=origin)
        issued=origin+timedelta(seconds=1)
        forecast_receipt=store.put_bytes(enc(pred),source_uri="fixture://OR/sealed-forecast",source_type="synthetic_forecast",
                                          retrieved_at=issued.isoformat(),media_type="application/json")
        entry=at(n)-timedelta(hours=8); end=at(n+4); label_received=stamp(n+4)
        later=capture(store,bars[:n+5],label_received)
        completed,_=from_refs(store,later,label_received+timedelta(seconds=1),n+5)
        sealed=json.loads(store.get_bytes(forecast_receipt.sha256))
        assert dt(forecast_receipt.retrieved_at)<entry
        future=completed[n:n+5]
        label=excursion_label(future[0]["open"],[x["low"] for x in future],[x["high"] for x in future],"LONG_ADVERSE",5)
        calibration.append(dict(key=dict(qkey),fit_at=fit_at,origin=origin,issued_at=issued,
            decision_at=issued+timedelta(seconds=1),entry_at=entry,label_end=end,label_received_at=label_received,
            variance=sealed["variance"],excursion=label))
        calibration_lineage.append({"forecast_sha":forecast_receipt.sha256,"forecast_receipt":forecast_receipt.receipt_id,
                                     "label_sha":later[0].sha256,"label_receipt":later[0].receipt_id,
                                     "origin":origin.isoformat()})
    cal_at=stamp(511,15)
    cal=calibrate_excursion(calibration,qkey,calibration_at=cal_at,p=.95)
    check("20 distinct issued synthetic calibration forecasts",cal["n"]==20 and cal["rank"]==20)
    n=516;origin=stamp(n-1,10);ref=capture(store,bars[:n],stamp(n-1))
    pred=predict(n,ref,actual_origin=origin)
    q=forecast_excursion(pred["variance"],cal,qkey,origin=origin)
    check("actual P/EWMA and scaled excursion connected",math.isfinite(pred["predicted_log_return"]) and len(pred["variance"])==5 and q>=0)
    # No closure or mutable in-memory calibration in the replay transform.
    # All numerical inputs are content-addressed; their real receipt clocks
    # must be checked separately by the trusted source gate, as above.
    serial_training=[{k:(v.isoformat() if isinstance(v,datetime) else v) for k,v in row.items()} for row in training]
    serial_calibration=[{k:(v.isoformat() if isinstance(v,datetime) else v) for k,v in row.items()} for row in calibration]
    training_ref=store.put_bytes(enc(serial_training),source_uri="fixture://OR/training-replay",source_type="synthetic_fixture",
                                 retrieved_at=fit_at.isoformat(),media_type="application/json")
    cal_input=store.put_bytes(enc({"rows":serial_calibration,"lineage":calibration_lineage}),
                             source_uri="fixture://OR/calibration-replay",source_type="synthetic_fixture",
                             retrieved_at=cal_at.isoformat(),media_type="application/json")
    params={"fit_receipt":fit_ref[0].receipt_id,"current_receipt":ref[0].receipt_id,
            "fit_captured_at":fit_receipt.isoformat(),"current_captured_at":stamp(n-1).isoformat(),
            "calibration_identity":cal["identity"],"origin":origin.isoformat(),"fit_at":fit_at.isoformat(),
            "calibration_at":cal_at.isoformat(),"pkey":pkey,"qkey":qkey,"level":.95,
            "calendar_start":base.isoformat(),"expected_fit_n":fit_n,"expected_current_n":n,
            "training_receipt":training_ref.receipt_id,"calibration_receipt":cal_input.receipt_id}
    inputs=[fit_ref[0].sha256,ref[0].sha256,training_ref.sha256,cal_input.sha256]
    artifact=store.derive(inputs,transform_name="or-fixture-forecast",
        transform_version="2",transform=pure_transform,parameters=params,created_at=(origin+timedelta(seconds=1)).isoformat())
    check("all four numerical inputs pinned",len(artifact.input_sha256s)==4)
    check("byte-identical canonical derived replay",store.verified_derived(artifact.artifact_id,transform_name="or-fixture-forecast",
          transform_version="2",transform=pure_transform)==artifact)
    expected={**pred,"excursion":q}
    check("pure transform exactly matches original candidate",json.loads(store.get_bytes(artifact.output_sha256))==expected)
    wrong=json.loads(store.get_bytes(cal_input.sha256));wrong["rows"][-1]["excursion"]+=.1
    raw=[store.get_bytes(h) for h in inputs]
    reject("changed calibration cannot reuse frozen identity",lambda:pure_transform(tuple(raw[:3]+[enc(wrong)]),params))
    # Verify a fresh process with only the artifact ID and evidence store path.
    import subprocess,sys
    child=subprocess.run([sys.executable,"-c",
        "from pathlib import Path; from quant.dataplane.evidence import EvidenceStore; from research.edge_lab.discovery.experiments.or_forecast.checks.fixture_transform import transform; import sys; "
        "s=EvidenceStore(Path(sys.argv[1])); a=s.verified_derived(sys.argv[2],transform_name='or-fixture-forecast',transform_version='2',transform=transform); print(a.output_sha256)",
        temp,artifact.artifact_id],capture_output=True,text=True)
    check("fresh process replay from persisted evidence only",child.returncode==0 and child.stdout.strip()==artifact.output_sha256)
    issued=origin+timedelta(seconds=1); entry=at(n)-timedelta(hours=8)
    label_ref=capture(store,bars[:n+5],stamp(n+4))
    completed,_=from_refs(store,label_ref,stamp(n+4,10),n+5)
    future=completed[n:n+5]
    prices=np.array([completed[n-1]["close"]]+[x["close"] for x in future])
    y=terminal_log_return(future[0]["open"],future[-1]["close"])
    actual_var=float(np.square(np.diff(np.log(prices))).sum())
    adverse=excursion_label(future[0]["open"],[x["low"] for x in future],[x["high"] for x in future],"LONG_ADVERSE",5)
    sealed=json.loads(store.get_bytes(artifact.output_sha256))
    row=dict(key=skey,origin=origin,issued_at=issued,decision_at=issued+timedelta(seconds=1),
             entry_at=entry,label_end=at(n+4),label_received_at=stamp(n+4),
             actual={"direction":y,"variance":actual_var,"excursion":adverse},
             predictions={"direction":{"ZERO":0.,"P":sealed["predicted_log_return"]},
                          "variance":{"EWMA":sealed["raw_second_moment"]},
                          "excursion":{"SCALED":sealed["excursion"]}})
    score=score_common_origins([row],key=skey,models={"direction":["ZERO","P"],"variance":["EWMA"],"excursion":["SCALED"]},
        level=.95,scored_at=stamp(n+4,10),expected_origins=[origin])
    check("one exact origin evaluated through actual scoring",score["n"]==1)
    check("raw moment used for raw squared target; centered variance retained for risk",
          all(m>=v for m,v in zip(sealed["raw_second_moment"],sealed["variance"])) and
          math.isclose(score["mean_loss"]["variance"]["EWMA"],
              actual_var/sum(sealed["raw_second_moment"])-math.log(max(actual_var,1e-12)/sum(sealed["raw_second_moment"]))-1,
              rel_tol=1e-12,abs_tol=1e-12))
    # Outcome is synthetic QA, not statistical/economic result; don't print scores.
    late=capture(store,bars[:n],origin+timedelta(seconds=1))
    check("same bytes different receipt identity",late[0].sha256==ref[0].sha256 and late[0].receipt_id!=ref[0].receipt_id)
    reject("later receipt cannot borrow old hash availability",lambda:from_refs(store,late,origin,n))
    reject("missing explicit capture id",lambda:read_at(store,"receipt:absent",ref[0].sha256,ref[1].validation_id,origin,n))
    reject("wrong validation identity",lambda:read_at(store,ref[0].receipt_id,ref[0].sha256,fit_ref[1].validation_id,origin,n))
    bad_route=dict(route);bad_route["permission_state"]="UNKNOWN"
    reject("unknown source rights",lambda:read_at(store,ref[0].receipt_id,ref[0].sha256,ref[1].validation_id,origin,n,bad_route))
    bad_route=dict(route);bad_route["contains_outcome"]=True
    reject("outcome-bearing route metadata",lambda:read_at(store,ref[0].receipt_id,ref[0].sha256,ref[1].validation_id,origin,n,bad_route))
    reject("missing bar in independent calendar",lambda:from_refs(store,ref,origin,n+1))
    changed=copy.deepcopy(bars[:n]);changed[10]["close"]*=1.00001
    revised=capture(store,changed,stamp(n-1))
    reject("training snapshot revision",lambda:predict(n,revised,actual_origin=origin))
    # Tampering stored raw bytes triggers canonical evidence integrity.
    path=store.object_path(ref[0].sha256);original=path.read_bytes()
    path.write_bytes(original+b" ")
    reject("raw content tamper",lambda:from_refs(store,ref,origin,n),(EvidenceCorruptionError,))
    path.write_bytes(original)
    check("canonical evidence manifest audit",store.audit_manifest())
print("RESULT",count,"synthetic end-to-end receipt/forecast assertions, not a market run")
print("SHA256 test_evidence_pipeline.py",hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
