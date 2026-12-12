from datetime import datetime,timedelta,timezone
from pathlib import Path
import numpy as np,math,hashlib
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast,qlike,fit_arch,params_dict
rng=np.random.default_rng(20261212);N=620;train_n=500
r=np.empty(N);s=.0001
for i in range(N):
    r[i]=np.sqrt(s)*rng.standard_t(9)*np.sqrt(7/9)
    s=.000003+.06*r[i]**2+.10*r[i]**2*(r[i]<0)+.85*s
rv=np.maximum(1e-10,.6*r**2+.4*np.abs(rng.normal(.0001,.00004,N)))
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
cl=[base+timedelta(days=i) for i in range(N)];re=[t+timedelta(minutes=5) for t in cl]
n=510
kw=dict(r=r[:n],rv=rv[:n],close_at=cl[:n],received_at=re[:n],expected_close=cl[:n],
        fit_at=cl[train_n-1]+timedelta(minutes=10),origin=cl[n-1]+timedelta(minutes=10),
        train_n=train_n,horizon=5,return_unit="decimal",variance_unit="decimal_squared")
count=0
def check(label,cond):
    global count
    assert cond,label
    count+=1;print("PASS",label)
old=causal_prefix_forecast(**kw)
d=causal_prefix_forecast(**kw,return_targets=True)
for name in old:
    check(name+" conditional variance unchanged",np.array_equal(d["conditional_variance"][name],old[name]))
    check(name+" raw moment identity",np.array_equal(d["raw_second_moment"][name],old[name]+d["model_mean"][name]**2))
check("EWMA fixed mean",math.isclose(d["model_mean"]["EWMA"],r[:train_n].mean(),rel_tol=1e-12))
check("HAR-P fixed mean convention",d["model_mean"]["HAR-P"]==d["model_mean"]["EWMA"])
p=params_dict(fit_arch(r[:train_n]*100,"GJR-t"))
check("GJR actual fit mean",d["model_mean"]["GJR-t"]==p["mu"]/100)
x=causal_prefix_forecast(**{**kw,"r":r[:n]+.03},models=("EWMA","HAR-P"),return_targets=True)
for name in x["conditional_variance"]:
    check(name+" drift shift leaves centered variance invariant",np.allclose(x["conditional_variance"][name],old[name],rtol=1e-10,atol=0))
    check(name+" raw moment captures drift",np.all(x["raw_second_moment"][name]>d["raw_second_moment"][name]))
# two-point distribution, exactly centered variance .0001, mean .02
outcomes=np.square(np.array([.01,.03]))
loss_var=qlike(outcomes,np.array([.0001,.0001])).mean()
loss_second=qlike(outcomes,np.array([.0005,.0005])).mean()
check("expected QLIKE is minimized by raw second moment, not centered variance",loss_second<loss_var)
check("sum of raw moments is not squared cumulative return",math.isclose(.0005*5,.0025) and not math.isclose(.0001*5+(.02*5)**2,.0025))
try:causal_prefix_forecast(**kw,return_targets="true")
except ValueError:check("strict target selector",True)
else:raise AssertionError("ambiguous selector")
print("RESULT",count,"target-identity assertions; synthetic only")
print("SHA256 test_variance_targets.py",hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
