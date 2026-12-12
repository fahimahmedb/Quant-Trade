from datetime import datetime, timedelta, timezone
from pathlib import Path
import math,copy,hashlib
import numpy as np
from research.edge_lab.discovery.experiments.or_forecast.scoring import score_common_origins,fill_accounting
base=datetime(2020,1,1,20,tzinfo=timezone.utc)
key=dict(instrument="SYNTH",source="fixture",session="fixture-5",horizon=5,
 direction_target="OPEN_TO_CLOSE_LOG",variance_target="CLOSE_TO_CLOSE_SUM_SQUARED",excursion_target="LONG_ADVERSE")
models={"direction":["ZERO","P"],"variance":["EWMA","GJR-t"],"excursion":["FIXED","SCALED"]}
def row(i):
 o=base+timedelta(days=i*6)
 return dict(key=dict(key),origin=o,issued_at=o+timedelta(seconds=1),decision_at=o+timedelta(seconds=2),
  entry_at=o+timedelta(hours=1),label_end=o+timedelta(days=5),label_received_at=o+timedelta(days=5,minutes=1),
  actual={"direction":.01,"variance":.0005,"excursion":.03},
  predictions={"direction":{"ZERO":0.,"P":.01},"variance":{"EWMA":[.0001]*5,"GJR-t":[.0002]*5},
  "excursion":{"FIXED":.02,"SCALED":.04}})
rows=[row(i) for i in range(3)]; cut=base+timedelta(days=30)
def score(r=rows,**k):
 return score_common_origins(r,**{**dict(key=key,models=models,level=.95,scored_at=cut,expected_origins=[x["origin"] for x in rows]),**k})
count=0
def check(label,cond):
 global count
 assert cond,label
 count+=1;print("PASS",label)
def reject(label,fn):
 global count
 try:fn()
 except ValueError as e:
  count+=1;print("PASS",label,":",e);return
 raise AssertionError("accepted "+label)
s=score()
check("same 3 origins",s["n"]==3 and len(s["per_origin"])==3)
check("direction zero and P losses",math.isclose(s["mean_loss"]["direction"]["ZERO"],.0001) and s["mean_loss"]["direction"]["P"]==0)
check("canonical QLIKE optimum",abs(s["mean_loss"]["variance"]["EWMA"])<1e-12 and s["mean_loss"]["variance"]["GJR-t"]>0)
check("pinball both tails",math.isclose(s["mean_loss"]["excursion"]["FIXED"],.0095) and math.isclose(s["mean_loss"]["excursion"]["SCALED"],.0005))
check("breaches counted",s["exceedances"]=={"FIXED":3,"SCALED":0})
a=copy.deepcopy(rows); del a[-1]["predictions"]["variance"]["GJR-t"]
reject("unequal model availability",lambda:score(a))
a=copy.deepcopy(rows);a[-1]["label_received_at"]=cut
reject("label not available",lambda:score(a))
a=copy.deepcopy(rows);a[-1]["issued_at"]=a[-1]["entry_at"]
reject("late forecast",lambda:score(a))
a=copy.deepcopy(rows);a[-1]=copy.deepcopy(a[-2])
reject("duplicate interval",lambda:score(a))
a=copy.deepcopy(rows);a[-1]["predictions"]["variance"]["EWMA"]=[.0001]*4
reject("wrong variance horizon",lambda:score(a))
a=copy.deepcopy(rows);a[-1]["actual"]["excursion"]=-.1
reject("negative excursion",lambda:score(a))
reject("empty sample",lambda:score([]))
reject("whole origin silently omitted",lambda:score(rows[:2]))
reject("target substitution",lambda:score(key={**key,"variance_target":"PARKINSON"}))
kw=dict(reference_capital=1000.,quantity=5.,buy_fill=100.2,sell_fill=103.8,
        entry_mid=100.,exit_mid=104.,entry_fee=1.,exit_fee=1.,financing=.5,other_cost=.5,
        planned_at=base,decision_at=base+timedelta(seconds=1),entry_at=base+timedelta(hours=1),
        decision_reference_price=100.,decision_reference_at=base-timedelta(seconds=1),
        downside_log_quantile=.02,risk_budget=.02)
f=fill_accounting(**kw)
check("exact net after all costs",math.isclose(f["net_pnl"],15.) and math.isclose(f["net_on_reference_capital"],.015))
check("gross and shortfall",math.isclose(f["gross_pnl"],20.) and math.isclose(f["implementation_shortfall"],2.) and f["other_friction"]==3.)
check("ex ante risk scale",math.isclose(f["forecast_risk"],.5*(1-math.exp(-.02))))
gap=fill_accounting(**{**kw,"entry_mid":110.,"buy_fill":110.2})
check("future entry gap does not change planned risk",gap["forecast_risk"]==f["forecast_risk"] and gap["planned_exposure"]==f["planned_exposure"])
check("gap reflected in realized exposure",gap["actual_exposure"]==.55 and f["actual_exposure"]==.5)
reject("reference price received after plan",lambda:fill_accounting(**{**kw,"decision_reference_at":kw["entry_at"]}))
cash=fill_accounting(**{**kw,"quantity":0.,"entry_fee":0.,"exit_fee":0.,"financing":0.,"other_cost":0.})
check("no trade baseline",cash["net_pnl"]==0 and cash["forecast_risk"]==0)
reject("cash cannot hide trading costs",lambda:fill_accounting(**{**kw,"quantity":0.}))
reject("risk budget gate",lambda:fill_accounting(**{**kw,"risk_budget":.001}))
reject("leverage not admitted",lambda:fill_accounting(**{**kw,"quantity":11.}))
reject("late order plan",lambda:fill_accounting(**{**kw,"planned_at":kw["entry_at"]}))
reject("missing finite actual cost",lambda:fill_accounting(**{**kw,"other_cost":float("nan")}))
print("RESULT",count,"scoring/cash-accounting assertions; synthetic only; no empirical PNL")
