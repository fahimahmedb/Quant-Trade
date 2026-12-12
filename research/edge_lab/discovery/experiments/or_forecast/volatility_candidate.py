"""Causal OR V3 adapter; reuses the unchanged canonical volatility primitives."""
import numpy as np
from volatility import ewma_path, garch_path, fit_arch, params_dict, garch_multistep, fit_har, har_forecast, har_design, qlike

def causal_prefix_forecast(r, rv, *, close_at, received_at, expected_close,
                           fit_at, origin, train_n, horizon,
                           return_unit, variance_unit, models=("EWMA","GJR-t","HAR-P"), return_targets=False):
    """Research-only candidate: fixed-fit EWMA/GJR-t/HAR-P on an available prefix.

    expected_close is supplied by the already qualified source/calendar, not
    inferred here. r and rv must be aligned; rv is Parkinson variance, not RV
    from intraday ticks. Output is daily decimal-return variance (not vol).
    Each origin is strict: simultaneous receipt is not proved ordered.
    return_targets=True also gives each model's fixed conditional mean and
    its raw second moment E[r^2|F] = conditional_variance + mean^2.
    HAR-P adopts the training mean convention used for its scale conversion.
    Only the raw second moment matches a sum of uncentered squared returns.
    This is not a forecast of the square of a cumulative return.
    """
    from datetime import datetime, timezone

    def utc(t):
        if not isinstance(t, datetime) or t.utcoffset() is None:
            raise ValueError("timezone-aware datetime required")
        return t.astimezone(timezone.utc)

    if type(return_targets) is not bool:
        raise ValueError("invalid output target selector")
    at, fit = utc(origin), utc(fit_at)
    if fit > at:
        raise ValueError("fit after origin")
    if type(train_n) is not int or type(horizon) is not int or horizon < 1:
        raise ValueError("invalid train size or horizon")
    if (not models or len(set(models)) != len(models)
            or not set(models) <= {"EWMA","GJR-t","HAR-P"}):
        raise ValueError("invalid model selection")
    factor = {"decimal":100., "percent":1.}.get(return_unit)
    if factor is None:
        raise ValueError("inconsistent units")
    r = np.asarray(r,dtype=float)
    if r.ndim != 1:
        raise ValueError("unaligned arrays")
    if rv is None:
        if "HAR-P" in models or variance_unit is not None:
            raise ValueError("range variance missing for requested model")
    else:
        if variance_unit != {"decimal":"decimal_squared","percent":"percent_squared"}[return_unit]:
            raise ValueError("inconsistent units")
        rv=np.asarray(rv,dtype=float)
        if rv.ndim!=1 or len(r)!=len(rv):
            raise ValueError("unaligned arrays")
    n = len(r)
    if not 28 <= train_n <= n:
        raise ValueError("insufficient training prefix")
    closes, received, expected = [list(map(utc, ts)) for ts in
                                  (close_at, received_at, expected_close)]
    if not (len(closes) == len(received) == n) or closes != expected:
        raise ValueError("incomplete or misaligned calendar")
    if any(a >= b for a, b in zip(closes, closes[1:])):
        raise ValueError("unordered or duplicate close")
    if any(c > a or a >= at for c, a in zip(closes, received)):
        raise ValueError("receipt unavailable or impossible")
    if any(a >= fit for a in received[:train_n]):
        raise ValueError("training not available at fit")
    if not np.all(np.isfinite(r)):
        raise ValueError("invalid observation")
    if rv is not None and (not np.all(np.isfinite(rv)) or np.any(rv<0)):
        raise ValueError("invalid observation")

    # Existing ARCH implementation expects returns in percent.
    r=r*factor
    rv=None if rv is None else rv*factor**2
    if not np.all(np.isfinite(r)) or (rv is not None and not np.all(np.isfinite(rv))):
        raise ValueError("unit conversion overflow")
    train=r[:train_n]
    if train.var()<=0:
        raise ValueError("degenerate training")
    out={}; means={}
    if "EWMA" in models:
        mu=train.mean()
        ew=ewma_path(train)[-1]
        for value in r[train_n:]:
            ew=.94*ew+.06*(value-mu)**2
        out["EWMA"]=np.repeat(ew,horizon)
        means["EWMA"]=float(mu/100)
    if "GJR-t" in models:
        result=fit_arch(train,"GJR-t")
        if result.convergence_flag!=0:
            raise ValueError("GJR fit failed")
        p=params_dict(result)
        alpha,beta,gamma=p["alpha[1]"],p["beta[1]"],p["gamma[1]"]
        if (not all(np.isfinite(v) for v in p.values()) or p["omega"]<=0
                or alpha<0 or beta<0 or alpha+gamma<0
                or alpha+gamma/2+beta>1+1e-8 or p["nu"]<=2):
            raise ValueError("invalid GJR fit")
        gjr=garch_path(train,p,gjr=True)[-1]
        for value in r[train_n:]:
            e=value-p["mu"]
            gjr=p["omega"]+(alpha+gamma*(e<0))*e**2+beta*gjr
        out["GJR-t"]=garch_multistep(gjr,p,True,horizon)
        means["GJR-t"]=float(p["mu"]/100)
    if "HAR-P" in models:
        rv_train=rv[:train_n]
        if rv_train.mean()<=0:
            raise ValueError("degenerate training")
        X,_=har_design(rv_train)
        if np.linalg.matrix_rank(X)<X.shape[1]:
            raise ValueError("singular HAR training")
        out["HAR-P"]=har_forecast(rv,fit_har(rv_train,train),horizon)
        means["HAR-P"]=float(train.mean()/100)
    if any(not np.all(np.isfinite(v) & (v > 0)) for v in out.values()):
        raise ValueError("invalid forecast variance")
    variance={name: values / 10000 for name, values in out.items()}
    if not return_targets:
        return variance
    second={name: values+means[name]**2 for name,values in variance.items()}
    if any(not np.all(np.isfinite(v)&(v>0)) for v in second.values()):
        raise ValueError("invalid forecast second moment")
    return {"conditional_variance":variance,"model_mean":means,
            "raw_second_moment":second}
