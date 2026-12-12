from datetime import datetime, timedelta, timezone
from pathlib import Path
import hashlib, numpy as np
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast, ewma_path, garch_path, fit_arch, params_dict, garch_multistep, fit_har, har_forecast

rng=np.random.default_rng(20261212)
N=620; fit_n=500
# Synthetic GJR-like path, no market observations.
r=np.empty(N); s=.0001
for i in range(N):
    r[i]=np.sqrt(s)*rng.standard_t(9)*np.sqrt(7/9)
    s=.000003+.06*r[i]**2+.10*r[i]**2*(r[i]<0)+.85*s
rv=np.maximum(1e-10,(.6*r**2+.4*np.abs(rng.normal(.0001,.00004,N))))
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
close=[base+timedelta(days=i) for i in range(N)]
received=[t+timedelta(minutes=5) for t in close]
fit_at=close[fit_n-1]+timedelta(minutes=10)
n=510
origin=close[n-1]+timedelta(minutes=10)
def args(n=n):
    return dict(r=r[:n],rv=rv[:n],close_at=close[:n],received_at=received[:n],
                expected_close=close[:n],fit_at=fit_at,origin=close[n-1]+timedelta(minutes=10),
                train_n=fit_n,horizon=5,return_unit="decimal",variance_unit="decimal_squared")
count=0
def check(label, cond):
    global count
    assert cond,label
    count+=1
    print("PASS",label)
def reject(label, **changes):
    global count
    a=args(); a.update(changes)
    try: causal_prefix_forecast(**a)
    except ValueError as exc:
        count+=1; print("PASS",label,":",str(exc)); return
    raise AssertionError("accepted "+label)
f=causal_prefix_forecast(**args())
check("three models", set(f)=={"EWMA","GJR-t","HAR-P"})
for name,v in f.items():
    check(name+" shape and positive finite",v.shape==(5,) and np.all(np.isfinite(v)&(v>0)))
# Direct independent reconstruction using exact canonical functions.
train=r[:fit_n]*100; tr=rv[:fit_n]*1e4
ew=ewma_path(train)[-1]; p=params_dict(fit_arch(train,"GJR-t"))
gj=garch_path(train,p,True)[-1]
for v in r[fit_n:n]*100:
    ew=.94*ew+.06*(v-train.mean())**2
    e=v-p["mu"]; gj=p["omega"]+(p["alpha[1]"]+p["gamma[1]"]*(e<0))*e**2+p["beta[1]"]*gj
check("EWMA fixed-fit replay",np.allclose(f["EWMA"],ew/1e4,rtol=1e-12,atol=0))
check("GJR fixed-fit replay",np.allclose(f["GJR-t"],garch_multistep(gj,p,True,5)/1e4,rtol=1e-12,atol=0))
check("HAR canonical replay",np.allclose(f["HAR-P"],har_forecast(rv[:n]*1e4,fit_har(tr,train),5)/1e4,rtol=1e-12,atol=0))
a=args();a.update(r=r[:n]*100,rv=rv[:n]*1e4,return_unit="percent",variance_unit="percent_squared")
ff=causal_prefix_forecast(**a)
for name in f: check(name+" unit invariance",np.allclose(f[name],ff[name],rtol=1e-12,atol=0))
a=args();a["horizon"]=1
ff=causal_prefix_forecast(**a)
for name in f: check(name+" 1-step first element",np.isclose(f[name][0],ff[name][0],rtol=1e-12,atol=0))
# Independent origin suffix perturbation; also reject a mistakenly supplied future row.
rr=r.copy(); vv=rv.copy();rr[n:]+=1;vv[n:]+=1
a=args();a.update(r=rr[:n],rv=vv[:n])
ff=causal_prefix_forecast(**a)
for name in f: check(name+" suffix invariant",np.array_equal(f[name],ff[name]))
a=args(n+1); a["origin"]=origin
reject("unavailable future row",**a)
reject("receipt equal origin",received_at=received[:n-1]+[origin])
reject("receipt before bar close",received_at=received[:n-1]+[close[n-1]-timedelta(seconds=1)])
reject("late training receipt",received_at=received[:fit_n-1]+[fit_at]+received[fit_n:n])
reject("fit after origin",fit_at=origin+timedelta(seconds=1))
reject("naive timezone",origin=origin.replace(tzinfo=None))
reject("duplicate close",close_at=close[:n-1]+[close[n-2]],expected_close=close[:n-1]+[close[n-2]])
reject("out of order",close_at=close[:n-2]+[close[n-1],close[n-2]],expected_close=close[:n-2]+[close[n-1],close[n-2]])
reject("calendar mismatch",expected_close=close[:n-1])
reject("shape mismatch",rv=rv[:n-1])
reject("unit mismatch",variance_unit="percent_squared")
reject("nan return",r=np.r_[r[:n-1],np.nan])
reject("negative variance",rv=np.r_[rv[:n-1],-1])
reject("too little training",train_n=27)
reject("zero horizon",horizon=0)
reject("zero return variance",r=np.zeros(n))
reject("zero range variance",rv=np.zeros(n))
reject("singular HAR",rv=np.full(n,.0001))
print("RESULT",count,"assertions; all synthetic; numpy",np.__version__)
