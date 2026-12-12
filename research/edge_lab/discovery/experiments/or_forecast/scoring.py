import math, statistics
from datetime import datetime, timezone
import numpy as np
from volatility import qlike

def _utc(t):
    if not isinstance(t,datetime) or t.utcoffset() is None:
        raise ValueError("timezone-aware datetime required")
    return t.astimezone(timezone.utc)

def score_common_origins(rows, *, key, models, level, scored_at, expected_origins):
    """Research scoring only. No weights, selection, admission or outcome fetch.
    Same predeclared model names and origins for every comparator on each axis.
    Caller must independently prove frozen protocol, clocks and source rights.
    """
    axes={"direction","variance","excursion"}
    if set(models)!=axes or any(not v or len(v)!=len(set(v)) for v in models.values()):
        raise ValueError("missing or duplicate predeclared model")
    if set(key)!={"instrument","source","session","horizon","direction_target","variance_target","excursion_target"}:
        raise ValueError("missing target identity")
    h=key["horizon"]
    if (type(h) is not int or h<1 or key["direction_target"]!="OPEN_TO_CLOSE_LOG"
        or key["variance_target"]!="CLOSE_TO_CLOSE_SUM_SQUARED"
        or key["excursion_target"] not in {"LONG_ADVERSE","SHORT_ADVERSE","FULL_RANGE"}):
        raise ValueError("target or horizon mismatch")
    if not math.isfinite(level) or not 0<level<1:
        raise ValueError("invalid level")
    cut=_utc(scored_at); previous_end=None; previous_origin=None; per=[]
    expected=[_utc(t).isoformat() for t in expected_origins]
    for row in rows:
        if row["key"]!=key:
            raise ValueError("mixed scoring identity")
        origin,issued,decision,entry,end,received=map(_utc,(row["origin"],row["issued_at"],
            row["decision_at"],row["entry_at"],row["label_end"],row["label_received_at"]))
        if not origin<=issued<=decision<entry<=end<=received<cut:
            raise ValueError("scoring clock violation")
        if (previous_origin is not None and origin<=previous_origin) or (previous_end is not None and entry<=previous_end):
            raise ValueError("duplicate or overlapping evaluation interval")
        previous_end,previous_origin=end,origin
        actual=row["actual"]; pred=row["predictions"]
        if set(pred)!=axes or set(actual)!=axes or any(set(pred[a])!=set(models[a]) for a in axes):
            raise ValueError("unequal model coverage")
        y,v,e=[actual[x] for x in ("direction","variance","excursion")]
        if not all(math.isfinite(x) for x in (y,v,e)) or min(v,e)<0:
            raise ValueError("invalid actual target")
        loss={"direction":{},"variance":{},"excursion":{}}
        for name,value in pred["direction"].items():
            if not math.isfinite(value):
                raise ValueError("invalid direction prediction")
            loss["direction"][name]=(y-value)**2
        for name,values in pred["variance"].items():
            if len(values)!=h or not all(math.isfinite(x) and x>0 for x in values):
                raise ValueError("invalid forecast variance")
            s=math.fsum(values)
            loss["variance"][name]=float(qlike(np.array([v]),np.array([s]))[0])
        breaches={}
        for name,q in pred["excursion"].items():
            if not math.isfinite(q) or q<0:
                raise ValueError("invalid quantile")
            diff=e-q
            loss["excursion"][name]=level*diff if diff>=0 else (level-1)*diff
            breaches[name]=int(e>q)
        if any(not math.isfinite(z) for m in loss.values() for z in m.values()):
            raise ValueError("nonfinite loss")
        per.append({"origin":origin.isoformat(),"loss":loss,"breaches":breaches})
    if not per:
        raise ValueError("empty common origin evaluation")
    if [r["origin"] for r in per]!=expected:
        raise ValueError("missing or unexpected predeclared origin")
    return {"n":len(per),"per_origin":per,
            "mean_loss":{a:{m:statistics.fmean(r["loss"][a][m] for r in per) for m in models[a]} for a in axes},
            "exceedances":{m:sum(r["breaches"][m] for r in per) for m in models["excursion"]}}

def fill_accounting(*, reference_capital, quantity, buy_fill, sell_fill, entry_mid, exit_mid,
                    entry_fee, exit_fee, financing, other_cost, planned_at, decision_at, entry_at,
                    decision_reference_price, decision_reference_at,
                    downside_log_quantile, risk_budget):
    """One completed unlevered long research fixture, no real order/fill service.
    Fixed reference capital, not a persistent Book. Actual costs must be supplied.
    Risk is the ex-ante forecasted downside loss proxy, not guaranteed maximum.
    """
    if not _utc(decision_reference_at)<_utc(planned_at)<=_utc(decision_at)<_utc(entry_at):
        raise ValueError("late plan")
    values=(reference_capital,quantity,buy_fill,sell_fill,entry_mid,exit_mid,
            entry_fee,exit_fee,financing,other_cost,downside_log_quantile,risk_budget,decision_reference_price)
    if not all(math.isfinite(x) for x in values):
        raise ValueError("nonfinite economic input")
    if reference_capital<=0 or quantity<0 or min(buy_fill,sell_fill,entry_mid,exit_mid,decision_reference_price)<=0:
        raise ValueError("invalid long-only fill")
    if min(entry_fee,exit_fee,financing,other_cost,downside_log_quantile,risk_budget)<0 or risk_budget>1:
        raise ValueError("invalid friction or risk")
    fees=entry_fee+exit_fee+financing+other_cost
    if quantity==0 and fees!=0:
        raise ValueError("no-trade fixture must not incur trading costs")
    if quantity*buy_fill+entry_fee>reference_capital+1e-12:
        raise ValueError("unfunded or levered fixture")
    # Reference mid separates exposure from spread/implementation shortfall.
    planned_exposure=quantity*decision_reference_price/reference_capital
    actual_exposure=quantity*entry_mid/reference_capital
    if planned_exposure>1+1e-12 or actual_exposure>1+1e-12:
        raise ValueError("reference exposure exceeds capital")
    # Future entry-mid cannot set ex-ante risk. Keep actual exposure diagnostic.
    risk=planned_exposure*(-math.expm1(-downside_log_quantile))
    if risk>risk_budget+1e-12:
        raise ValueError("ex ante risk budget exceeded")
    gross=quantity*(exit_mid-entry_mid)
    shortfall=quantity*((buy_fill-entry_mid)+(exit_mid-sell_fill))
    net=quantity*(sell_fill-buy_fill)-fees
    if not math.isclose(net,gross-shortfall-fees,rel_tol=1e-12,abs_tol=1e-12):
        raise ValueError("cash reconciliation failed")
    return {"planned_exposure":planned_exposure,"actual_exposure":actual_exposure,"forecast_risk":risk,
            "gross_pnl":gross,"implementation_shortfall":shortfall,
            "other_friction":fees,"net_pnl":net,"net_on_reference_capital":net/reference_capital}
