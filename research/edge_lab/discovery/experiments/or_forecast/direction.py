import math, hashlib, json
from datetime import datetime, timezone
import numpy as np
from .legacy_fit import fit

def _utc(t):
    if not isinstance(t,datetime) or t.utcoffset() is None:
        raise ValueError("timezone-aware datetime required")
    return t.astimezone(timezone.utc)

def p_features(close, *, close_at, received_at, expected_close, origin):
    """Existing OR P baseline: only completed closes, no future path."""
    at=_utc(origin)
    close=np.asarray(close,dtype=float)
    c,a,e=[list(map(_utc,x)) for x in (close_at,received_at,expected_close)]
    if close.ndim!=1 or len(close)<61 or not(len(c)==len(a)==len(close)) or c!=e:
        raise ValueError("incomplete P history")
    if any(x>=y for x,y in zip(c,c[1:])) or any(x>y or y>=at for x,y in zip(c,a)):
        raise ValueError("unavailable or unordered P bar")
    if not np.all(np.isfinite(close)&(close>0)):
        raise ValueError("invalid P close")
    p=[math.log(close[-1]/close[-1-j]) for j in (5,20,60)]
    p.append(float(np.mean([abs(math.log(close[j]/close[j-1])) for j in range(len(close)-10,len(close))])))
    return p

def terminal_log_return(entry_open,exit_close):
    if not all(math.isfinite(x) and x>0 for x in (entry_open,exit_close)):
        raise ValueError("invalid label price")
    return math.log(exit_close/entry_open)

def fit_direction(rows,key,*,fit_at):
    """REUSE original fixed lambda=1 ridge. Input labels are completed historical
    intervals only; timestamps and source versions must be externally proven."""
    if set(key)!={"instrument","source","session","model","horizon","target"}:
        raise ValueError("incomplete model identity")
    if key["model"]!="P-ridge-lambda1" or key["horizon"]!=5 or key["target"]!="OPEN_TO_CLOSE_LOG":
        raise ValueError("different experiment identity")
    cut=_utc(fit_at); X=[]; y=[]; payload=[]; prev=None; previous_origin=None
    for row in rows:
        if row["key"]!=key:
            raise ValueError("mixed direction model identity")
        a,o,entry,end,received=map(_utc,(row["features_available_at"],row["origin"],row["entry_at"],row["label_end"],row["label_received_at"]))
        if not a<o<entry<=end<=received<cut:
            raise ValueError("direction training clock violation")
        if (previous_origin is not None and o<=previous_origin) or (prev is not None and entry<=prev):
            raise ValueError("overlapping or duplicate direction interval")
        prev,previous_origin=end,o
        v=np.asarray(row["P"],dtype=float)
        label=row["y"]
        if v.shape!=(4,) or not np.all(np.isfinite(v)) or not math.isfinite(label):
            raise ValueError("invalid direction training value")
        X.append(v.tolist()); y.append(float(label))
        payload.append(dict(available=a.isoformat(),origin=o.isoformat(),entry=entry.isoformat(),
                            end=end.isoformat(),received=received.isoformat(),P=v.tolist(),y=float(label)))
    if len(X)<60:
        raise ValueError("historical minimum 60 training rows")
    # Exact recovered fit() function. No new hyperparameter or feature search.
    model=fit(X,y,lam=1)
    meta={"key":dict(key),"fit_at":cut.isoformat(),"n":len(X),
          "rows_sha256":hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(",",":")).encode()).hexdigest()}
    meta["identity"]=hashlib.sha256(json.dumps(meta,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return model,meta

def direction_forecast(rows,key,*,fit_at,origin,close,close_at,received_at,expected_close):
    if _utc(fit_at)>=_utc(origin):
        raise ValueError("direction model unavailable at decision")
    p=p_features(close,close_at=close_at,received_at=received_at,
                 expected_close=expected_close,origin=origin)
    model,meta=fit_direction(rows,key,fit_at=fit_at)
    value=float(model([p])[0])
    if not math.isfinite(value):
        raise ValueError("nonfinite direction forecast")
    return {"predicted_log_return":value,"P":p,"fit_identity":meta["identity"],"n_train":meta["n"]}
