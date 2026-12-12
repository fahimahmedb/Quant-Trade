from datetime import datetime, timezone
import hashlib, json, math

def _utc(t):
    if not isinstance(t, datetime) or t.utcoffset() is None:
        raise ValueError("timezone-aware datetime required")
    return t.astimezone(timezone.utc)

def excursion_label(entry, lows, highs, target, horizon):
    """Executable-entry log excursion; not a KO model or terminal return."""
    if type(horizon) is not int or horizon < 1:
        raise ValueError("invalid horizon")
    if len(lows) != horizon or len(highs) != horizon:
        raise ValueError("incomplete realized interval")
    values=[entry,*lows,*highs]
    if not all(math.isfinite(x) and x>0 for x in values):
        raise ValueError("invalid price")
    if any(l>h for l,h in zip(lows,highs)) or not lows[0]<=entry<=highs[0]:
        raise ValueError("invalid geometry")
    if target=="LONG_ADVERSE":
        return max(0.,math.log(entry/min(lows)))
    if target=="SHORT_ADVERSE":
        return max(0.,math.log(max(highs)/entry))
    if target=="FULL_RANGE":
        return math.log(max(highs)/min(lows))
    raise ValueError("unknown target")

def _scale(variances,h):
    v=list(variances)
    if len(v)!=h or not all(math.isfinite(x) and x>0 for x in v):
        raise ValueError("invalid variance horizon")
    return math.sqrt(math.fsum(v))

def calibrate_excursion(rows, key, *, calibration_at, p):
    """Reuse rank ceil((n+1)*p) on scaled realized excursions.

    Candidate QA only. Key fixes instrument/source/model/session/target/horizon.
    No exchangeability/coverage assertion; no automatic size or barrier.
    Only sealed forecasts and nonoverlapping completed labels admitted here.
    Timestamps require external immutable evidence, not merely caller assertions.
    A historical replay needs its own admission and explicit claim ceiling.
    """
    required={"instrument","source","model","session","target","horizon","variance_unit"}
    if set(key)!=required or not all(isinstance(key[k],str) and key[k]
                                    for k in required-{"horizon"}):
        raise ValueError("incomplete identity")
    h=key["horizon"]
    if type(h) is not int or h<1 or key["variance_unit"]!="decimal_squared":
        raise ValueError("invalid calibration units/horizon")
    if key["target"] not in {"LONG_ADVERSE","SHORT_ADVERSE","FULL_RANGE"}:
        raise ValueError("unknown target")
    if not (math.isfinite(p) and 0<p<1):
        raise ValueError("invalid rank level")
    cutoff=_utc(calibration_at)
    ratios=[]; sealed=[]; prior_end=None; prior_origin=None
    for row in rows:
        if row["key"]!=key:
            raise ValueError("mixed calibration identity")
        fit,origin,issued,decision,entry,end,received=map(_utc,(row["fit_at"],row["origin"],
            row["issued_at"],row["decision_at"],row["entry_at"],row["label_end"],row["label_received_at"]))
        if not fit<=origin<=issued<=decision<entry<=end<=received<cutoff:
            raise ValueError("causal calibration clock violation")
        if (prior_origin is not None and origin<=prior_origin) or (prior_end is not None and entry<=prior_end):
            raise ValueError("duplicate or overlapping calibration interval")
        prior_end,prior_origin=end,origin
        y=row["excursion"]
        if not math.isfinite(y) or y<0:
            raise ValueError("invalid realized excursion")
        ratio=y/_scale(row["variance"],h)
        if not math.isfinite(ratio):
            raise ValueError("invalid normalized excursion")
        ratios.append(ratio)
        sealed.append({"origin":origin.isoformat(),"issued":issued.isoformat(),
                       "fit":fit.isoformat(),"decision":decision.isoformat(),"entry":entry.isoformat(),
                       "end":end.isoformat(),"received":received.isoformat(),
                       "variance":[float(x) for x in row["variance"]],"excursion":float(y)})
    n=len(ratios); rank=math.ceil((n+1)*p)
    if rank>n:
        raise ValueError("insufficient sample for requested finite rank")
    q=sorted(ratios)[rank-1]
    core={"key":dict(key),"calibration_at":cutoff.isoformat(),"p":p,
          "n":n,"rank":rank,"ratio_quantile":q,
          "rows_sha256":hashlib.sha256(json.dumps(sealed,sort_keys=True,separators=(",",":")).encode()).hexdigest()}
    core["identity"]=hashlib.sha256(json.dumps(core,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    return core

def forecast_excursion(variances, calibration, key, *, origin):
    if key!=calibration["key"]:
        raise ValueError("forecast/calibration identity mismatch")
    core={k:v for k,v in calibration.items() if k!="identity"}
    expected=hashlib.sha256(json.dumps(core,sort_keys=True,separators=(",",":")).encode()).hexdigest()
    if expected!=calibration.get("identity"):
        raise ValueError("calibration mutation")
    if _utc(datetime.fromisoformat(calibration["calibration_at"]))>=_utc(origin):
        raise ValueError("calibration unavailable at forecast")
    q=calibration["ratio_quantile"]
    if not math.isfinite(q) or q<0:
        raise ValueError("invalid calibration ratio")
    forecast=q*_scale(variances,key["horizon"])
    if not math.isfinite(forecast):
        raise ValueError("nonfinite excursion forecast")
    return forecast
