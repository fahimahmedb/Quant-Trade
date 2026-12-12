from datetime import datetime, timedelta, timezone
from pathlib import Path
import math, copy, hashlib
from research.edge_lab.discovery.experiments.or_forecast.excursion import *
from research.edge_lab.discovery.experiments.or_forecast.volatility_candidate import causal_prefix_forecast
# Import existing synthetic-only candidate fixture without executing its test body.
# Integrate actual forecast by creating independent deterministic series.
import numpy as np
rng=np.random.default_rng(20261212); r=rng.normal(0,.01,500)
rv=np.maximum(1e-8,r**2+np.abs(rng.normal(.00008,.00002,500)))
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
cl=[base+timedelta(days=i) for i in range(len(r))]
re=[t+timedelta(minutes=5) for t in cl]
fit=cl[449]+timedelta(minutes=10); now=cl[-1]+timedelta(minutes=10)
fc=causal_prefix_forecast(r,rv,close_at=cl,received_at=re,expected_close=cl,
    fit_at=fit,origin=now,train_n=450,horizon=5,
    return_unit="decimal",variance_unit="decimal_squared",models=("EWMA",))
count=0
def check(label, cond):
    global count
    assert cond,label
    count+=1; print("PASS",label)
def reject(label,fn):
    global count
    try: fn()
    except ValueError as e:
        count+=1; print("PASS",label,":",e); return
    raise AssertionError("accepted "+label)
key=dict(instrument="SYNTH",source="fixture-v1",model="EWMA-fixed-fit-v1",
         session="fixture-5",target="LONG_ADVERSE",horizon=5,variance_unit="decimal_squared")
def fixture(n=100):
    out=[]
    for i in range(n):
        origin=base+timedelta(days=6*i-1000)
        out.append(dict(key=dict(key),fit_at=origin-timedelta(days=1),origin=origin,
                    issued_at=origin+timedelta(seconds=1),decision_at=origin+timedelta(seconds=2),entry_at=origin+timedelta(hours=1),
                    label_end=origin+timedelta(days=5),label_received_at=origin+timedelta(days=5,minutes=1),
                    variance=[.0001]*5,excursion=(i+1)*math.sqrt(.0005)/100))
    return out
cut=now-timedelta(days=1)
rows=fixture()
cal=calibrate_excursion(rows,key,calibration_at=cut,p=.95)
check("finite rank",cal["n"]==100 and cal["rank"]==96)
check("exact normalized rank",math.isclose(cal["ratio_quantile"],.96,rel_tol=1e-12))
check("deterministic identity",cal==calibrate_excursion(rows,key,calibration_at=cut,p=.95))
v=forecast_excursion(fc["EWMA"],cal,key,origin=now)
check("actual EWMA forecast connected",v>0 and math.isclose(v,.96*math.sqrt(sum(fc["EWMA"])),rel_tol=1e-12))
check("risk rescaling",math.isclose(forecast_excursion(fc["EWMA"]*4,cal,key,origin=now),2*v,rel_tol=1e-12))
check("long excursion",math.isclose(excursion_label(100,[99,95],[101,103],"LONG_ADVERSE",2),math.log(100/95)))
check("short excursion",math.isclose(excursion_label(100,[99,95],[101,103],"SHORT_ADVERSE",2),math.log(103/100)))
check("full amplitude",math.isclose(excursion_label(100,[99,95],[101,103],"FULL_RANGE",2),math.log(103/95)))
reject("entry outside first bar",lambda:excursion_label(100,[101,95],[102,103],"LONG_ADVERSE",2))
reject("missing realized bar",lambda:excursion_label(100,[99],[101],"LONG_ADVERSE",2))
reject("invalid realized price",lambda:excursion_label(100,[0,95],[101,103],"LONG_ADVERSE",2))
reject("insufficient .99 rank",lambda:calibrate_excursion(rows[:98],key,calibration_at=cut,p=.99))
check("minimum .99 rank",calibrate_excursion(rows[:99],key,calibration_at=cut,p=.99)["rank"]==99)
def alter(label,field,value):
    a=copy.deepcopy(rows);a[-1][field]=value
    reject(label,lambda:calibrate_excursion(a,key,calibration_at=cut,p=.95))
alter("label not yet available","label_received_at",cut)
alter("forecast issued after entry","issued_at",rows[-1]["entry_at"])
alter("decision precedes issuance","decision_at",rows[-1]["origin"])
alter("fit after decision","fit_at",rows[-1]["origin"]+timedelta(seconds=1))
alter("negative excursion","excursion",-.1)
alter("nonfinite variance","variance",[.0001]*4+[math.inf])
alter("wrong horizon","variance",[.0001]*4)
alter("mixed model","key",{**key,"model":"GJR-t"})
a=copy.deepcopy(rows);a[-1]=copy.deepcopy(a[-2])
reject("duplicate interval",lambda:calibrate_excursion(a,key,calibration_at=cut,p=.95))
a=copy.deepcopy(rows);a[-1]["entry_at"]=a[-2]["label_end"];a[-1]["origin"]=a[-1]["entry_at"]-timedelta(hours=1);a[-1]["issued_at"]=a[-1]["origin"]+timedelta(seconds=1);a[-1]["fit_at"]=a[-1]["origin"]-timedelta(days=1);a[-1]["decision_at"]=a[-1]["origin"]+timedelta(seconds=2)
reject("overlapping realized labels",lambda:calibrate_excursion(a,key,calibration_at=cut,p=.95))
reject("different target",lambda:forecast_excursion(fc["EWMA"],cal,{**key,"target":"SHORT_ADVERSE"},origin=now))
reject("calibration same origin",lambda:forecast_excursion(fc["EWMA"],cal,key,origin=cut))
bad=copy.deepcopy(cal);bad["ratio_quantile"]=0
reject("changed calibration",lambda:forecast_excursion(fc["EWMA"],bad,key,origin=now))
print("RESULT",count,"assertions; synthetic only; no direction or PNL")
