from pathlib import Path
import numpy as np
from research.edge_lab.discovery.experiments.or_forecast.checks.historical_volatility import garch_path_fold_only, garch_path, ewma_path
from volatility import garch_path as canonical_garch
import math
# No market file access. Test fixed parameters valid for GARCH(1,1) and GJR-t.
n=1000; r=.008*np.sin(1.23*np.arange(n))+.002*np.cos(.31*np.arange(n))
rng=np.random.default_rng(42)
count=0
def check(label,test):
    global count
    assert test,label
    count+=1;print("PASS",label)
for beta,alpha,gamma in ((.89,.08,.02),(.99,.004,.004),(.999,.0004,.0004)):
    p=dict(mu=0.,omega=1e-8,**{"alpha[1]":alpha,"beta[1]":beta,"gamma[1]":gamma})
    for tr in (80,750):
        t=tr+2; changed=r.copy();changed[t:]+=.03+.01*np.sin(np.arange(n-t))
        orig=garch_path_fold_only(r,p,tr,True)
        alter=garch_path_fold_only(changed,p,tr,True)
        expected=(np.var(changed)-np.var(r))*beta**t
        actual=alter[t]-orig[t]
        check(f"analytic full-array initialization effect beta={beta} tr={tr}",math.isclose(actual,expected,rel_tol=1e-7,abs_tol=1e-18))
        # Fixed initial-state formula (train only). Use historical/canonical recurrence on past-only.
        fixed_a=canonical_garch(r[:tr],p,True)[-1]
        fixed_b=canonical_garch(changed[:tr],p,True)[-1]
        for x,y in zip(r[tr:t],changed[tr:t]):
            fixed_a=p["omega"]+(alpha+gamma*(x<0))*(x-p["mu"])**2+beta*fixed_a
            fixed_b=p["omega"]+(alpha+gamma*(y<0))*(y-p["mu"])**2+beta*fixed_b
        check(f"fixed historical fold prefix invariant beta={beta} tr={tr}",fixed_a==fixed_b)
        print("SYNTHETIC_GJR",beta,tr,t,format(orig[t],".17g"),format(alter[t],".17g"),format(actual,".17g"),format(expected,".17g"),"relative",format(abs(actual)/orig[t],".8g"))
# Report source uses same whole-array EWMA call and train mean subtraction cancels.
tr=750;t=752; changed=r.copy();changed[t:]+=.03+.01*np.sin(np.arange(n-t))
ea=ewma_path(r-r[:tr].mean());eb=ewma_path(changed-changed[:tr].mean())
check("EWMA future mean survives long initialization",not math.isclose(ea[t],eb[t],rel_tol=1e-10,abs_tol=0))
check("EWMA supplied training mean cancels",np.allclose(ea,ewma_path(r),rtol=1e-14,atol=0))
# Algebra: one-step error includes centering every historical residual by future-dependent mean.
print("SYNTHETIC_EWMA",tr,t,ea[t],eb[t],"relative",abs(eb[t]-ea[t])/ea[t])
# A historical test compares two computations using the same contaminated input;
# equal output cannot prove independence from a changed suffix.
p=dict(mu=0.,omega=1e-8,**{"alpha[1]":.004,"beta[1]":.99,"gamma[1]":.004})
check("fold_only equals old path on same fixed input",np.array_equal(garch_path_fold_only(r,p,750,True),garch_path(r,p,True)))
check("fold_only old path both fail suffix test",garch_path_fold_only(r,p,750,True)[t]!=garch_path_fold_only(changed,p,750,True)[t])
print("RESULT",count,"synthetic assertions; no historical outcome recomputed")
