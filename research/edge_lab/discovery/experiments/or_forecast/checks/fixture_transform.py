"""Pure synthetic fixture transform; not a new storage or admission system."""
from datetime import datetime, timedelta
import json, math
import numpy as np
from research.edge_lab.discovery.experiments.or_forecast.direction import direction_forecast
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast
from research.edge_lab.discovery.experiments.or_forecast.excursion import calibrate_excursion, forecast_excursion

def transform(inputs,params):
    fit,cur,train,cal_input=map(json.loads,inputs)
    origin=datetime.fromisoformat(params["origin"])
    fit_at=datetime.fromisoformat(params["fit_at"])
    cal_at=datetime.fromisoformat(params["calibration_at"])
    t_fit=datetime.fromisoformat(params["fit_captured_at"])
    t_cur=datetime.fromisoformat(params["current_captured_at"])
    base=datetime.fromisoformat(params["calendar_start"])
    a,b=fit["bars"],cur["bars"]
    nf,n=params["expected_fit_n"],params["expected_current_n"]
    if len(a)!=nf or len(b)!=n or b[:nf]!=a:
        raise ValueError("pinned fit/current prefix mismatch")
    if (fit["instrument"],fit["source"])!=(cur["instrument"],cur["source"]) or (cur["instrument"],cur["source"])!=("SYNTH","fixture-v1"):
        raise ValueError("fixture identity mismatch")
    # Independent calendar and verified clocks were bound by the caller before
    # the derive. This pure replay does not claim trusted acquisition itself.
    times=[datetime.fromisoformat(r["close_at"]) for r in b]
    expected=[base+timedelta(days=i) for i in range(n)]
    received=[t_fit]*nf+[t_cur]*(n-nf)
    def decode_rows(rows,fields):
        return [{k:(datetime.fromisoformat(v) if k in fields else v) for k,v in r.items()} for r in rows]
    train=decode_rows(train,{"features_available_at","origin","entry_at","label_end","label_received_at"})
    rows=decode_rows(cal_input["rows"],{"fit_at","origin","issued_at","decision_at","entry_at","label_end","label_received_at"})
    cal=calibrate_excursion(rows,params["qkey"],calibration_at=cal_at,p=params["level"])
    if cal["identity"]!=params["calibration_identity"]:
        raise ValueError("calibration identity mismatch")
    price=np.array([r["close"] for r in b])
    returns=np.diff(np.log(price))
    rv=np.array([math.log(r["high"]/r["low"])**2/(4*math.log(2)) for r in b[1:]])
    d=direction_forecast(train,params["pkey"],fit_at=fit_at,origin=origin,close=price,
        close_at=times,received_at=received,expected_close=expected)
    v=causal_prefix_forecast(returns,rv,close_at=times[1:],received_at=received[1:],expected_close=expected[1:],
        fit_at=fit_at,origin=origin,train_n=nf-1,horizon=5,return_unit="decimal",variance_unit="decimal_squared",
        models=("EWMA",),return_targets=True)
    variance=v["conditional_variance"]["EWMA"].tolist()
    moment=v["raw_second_moment"]["EWMA"].tolist()
    q=forecast_excursion(variance,cal,params["qkey"],origin=origin)
    return json.dumps({"predicted_log_return":d["predicted_log_return"],"variance":variance,"raw_second_moment":moment,"fit_identity":d["fit_identity"],"excursion":q},
        sort_keys=True,separators=(",",":"),allow_nan=False).encode()
