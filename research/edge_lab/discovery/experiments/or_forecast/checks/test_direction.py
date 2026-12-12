from datetime import datetime,timedelta,timezone
from pathlib import Path
import math,copy,hashlib
import numpy as np
from research.edge_lab.discovery.experiments.or_forecast.direction import p_features, terminal_log_return, fit_direction, direction_forecast
from research.edge_lab.discovery.experiments.or_forecast.legacy_fit import fit
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast
from research.edge_lab.discovery.experiments.or_forecast.excursion import calibrate_excursion,forecast_excursion

# No market data. Fixed synthetic price path and weekly non-overlap geometry.
rng=np.random.default_rng(20261212); N=460
returns=rng.normal(.0001,.01,N); close=100*np.exp(np.cumsum(returns))
opens=np.r_[100,close[:-1]]*np.exp(rng.normal(0,.001,N))
rv=np.maximum(1e-8,returns**2+np.abs(rng.normal(.00008,.00002,N)))
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
times=[base+timedelta(days=i) for i in range(N)]
receipts=[t+timedelta(minutes=5) for t in times]
key=dict(instrument="SYNTH",source="fixture-v1",session="fixture-5",model="P-ridge-lambda1",
         horizon=5,target="OPEN_TO_CLOSE_LOG")
rows=[]
for i in range(61,386,5):
    origin=times[i-1]+timedelta(minutes=10)
    p=p_features(close[:i],close_at=times[:i],received_at=receipts[:i],
                 expected_close=times[:i],origin=origin)
    rows.append(dict(key=dict(key),features_available_at=receipts[i-1],origin=origin,
                     entry_at=times[i]-timedelta(hours=8),label_end=times[i+4],
                     label_received_at=receipts[i+4],P=p,y=terminal_log_return(opens[i],close[i+4])))
n=420; fit_at=times[390]+timedelta(minutes=10); now=times[n-1]+timedelta(minutes=10)
def kw(): return dict(rows=rows,key=key,fit_at=fit_at,origin=now,close=close[:n],
                      close_at=times[:n],received_at=receipts[:n],expected_close=times[:n])
count=0
def check(label,cond):
    global count
    assert cond,label
    count+=1;print("PASS",label)
def reject(label,**change):
    global count
    try: direction_forecast(**{**kw(),**change})
    except ValueError as e:
        count+=1;print("PASS",label,":",e);return
    raise AssertionError("accepted "+label)
f=direction_forecast(**kw())
legacy_p=[math.log(close[n-1]/close[n-1-j]) for j in (5,20,60)]
legacy_p.append(float(np.mean([abs(math.log(close[j]/close[j-1])) for j in range(n-10,n)])))
check("original P feature equality",np.array_equal(f["P"],legacy_p))
check("actual legacy fit equivalence",f["predicted_log_return"]==float(fit([x["P"] for x in rows],[x["y"] for x in rows],lam=1)([legacy_p])[0]))
check("65 nonoverlap labels",f["n_train"]==65)
check("repeatable fit identity",f==direction_forecast(**kw()))
c=close.copy();c[n:]*=7
check("future suffix ignored",f==direction_forecast(**{**kw(),"close":c[:n]}))
reject("future bar actually supplied",close=c[:n+1],close_at=times[:n+1],received_at=receipts[:n+1],expected_close=times[:n+1])
reject("61 required",close=close[:60],close_at=times[:60],received_at=receipts[:60],expected_close=times[:60])
reject("bad close",close=np.r_[close[:n-1],0])
reject("missing calendar",expected_close=times[:n-1])
reject("late feature",received_at=receipts[:n-1]+[now])
reject("fit at decision",fit_at=now)
reject("59 labels",rows=rows[:59])
a=copy.deepcopy(rows);a[-1]["label_received_at"]=fit_at
reject("label not available at fit",rows=a)
a=copy.deepcopy(rows);a[-1]["features_available_at"]=a[-1]["origin"]
reject("feature at origin",rows=a)
a=copy.deepcopy(rows);a[-1]["key"]["target"]="CLOSE_TO_CLOSE"
reject("mixed target",rows=a)
a=copy.deepcopy(rows);a[-1]=copy.deepcopy(a[-2])
reject("duplicate interval",rows=a)
a=copy.deepcopy(rows);a[-1]["P"]=[0.,0.,0.,float("nan")]
reject("nonfinite feature",rows=a)
reject("new horizon not implicit",key={**key,"horizon":1})
# Same origin, same price path, independent risk and direction output.
v=causal_prefix_forecast(returns[:n],rv[:n],close_at=times[:n],
    received_at=receipts[:n],expected_close=times[:n],fit_at=fit_at,origin=now,
    train_n=391,horizon=5,return_unit="decimal",variance_unit="decimal_squared",
    models=("EWMA",))
check("shared decision clock/horizon",len(v["EWMA"])==key["horizon"] and all(v["EWMA"]>0))
check("no decision or sizing returned",set(f)=={"predicted_log_return","P","fit_identity","n_train"})
print("RESULT",count,"direction integration assertions; synthetic only; no economic result")
