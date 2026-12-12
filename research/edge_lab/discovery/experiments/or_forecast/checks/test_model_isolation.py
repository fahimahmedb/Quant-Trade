from datetime import datetime, timedelta, timezone
import numpy as np
from unittest.mock import patch
from types import SimpleNamespace
import research.edge_lab.discovery.experiments.or_forecast.volatility_candidate as candidate
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast, fit_arch, params_dict
rng=np.random.default_rng(20261212); r=rng.normal(0,.01,500)
rv=np.maximum(1e-8,r**2+np.abs(rng.normal(.00008,.00002,500)))
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
cl=[base+timedelta(days=i) for i in range(len(r))]
re=[t+timedelta(minutes=5) for t in cl]
kw=dict(r=r,rv=rv,close_at=cl,received_at=re,expected_close=cl,
    fit_at=cl[449]+timedelta(minutes=10),origin=cl[-1]+timedelta(minutes=10),
    train_n=450,horizon=5,return_unit="decimal",variance_unit="decimal_squared")
count=0
def check(label,cond):
    global count
    assert cond,label
    count+=1; print("PASS",label)
def reject(label,**change):
    global count
    args={**kw,**change}
    try: causal_prefix_forecast(**args)
    except ValueError as e:
        count+=1;print("PASS",label,":",e);return
    raise AssertionError("accepted "+label)
p=params_dict(fit_arch(r[:450]*100,"GJR-t"))
print("ACTUAL_SYNTHETIC_GJR_BOUNDARY",p["alpha[1]"]+p["gamma[1]"])
bad=dict(p,**{"alpha[1]":0.0,"gamma[1]":-6.226464784008884e-10})
check("recorded invalid parameter boundary",bad["alpha[1]"]+bad["gamma[1]"]<0)
with patch.object(candidate,"fit_arch",return_value=SimpleNamespace(convergence_flag=0,params=bad)):
    reject("GJR invalid remains rejected",models=("GJR-t",))
for model in ("EWMA","HAR-P"):
    f=causal_prefix_forecast(**kw,models=(model,))
    check(model+" independent",set(f)=={model} and np.all(np.isfinite(f[model])&(f[model]>0)))
f=causal_prefix_forecast(**{**kw,"rv":None,"variance_unit":None},models=("EWMA",))
g=causal_prefix_forecast(**kw,models=("EWMA",))
check("missing range independent EWMA",np.array_equal(f["EWMA"],g["EWMA"]))
reject("missing range still blocks HAR",rv=None,variance_unit=None,models=("HAR-P",))
reject("unknown model",models=("UNKNOWN",))
reject("duplicate model",models=("EWMA","EWMA"))
reject("empty model set",models=())
print("RESULT",count,"model isolation assertions; no outcome data")
