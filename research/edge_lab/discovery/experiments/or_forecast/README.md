# OR V3 — research-only causal forecast primitives

This is a narrow connector in the existing Edge Lab research surface, not a new
runtime, registry, strategy, or authority. The old src/volatility.py is unchanged.
The OR P baseline (four past-price features, fixed ridge lambda=1), causal fixed-fit
EWMA/GJR-t/HAR-P, excursion calibration, common-origin loss scoring and isolated
unlevered synthetic fill accounting are research functions only. V3 distinguishes
centered variance from raw second moment per session. Old GARCH fold-only leakage
is preserved solely as a regression fixture with exact historical provenance.
The model-isolation boundary test injects the previously observed invalid GJR
parameter set, avoiding a platform-specific optimizer convergence assertion.

Run from repository root in an environment with numpy, scipy, arch:
```sh
PYTHONPATH=.:src python -m research.edge_lab.discovery.experiments.or_forecast.run_checks
```

All eight suites use synthetic paths and explicitly simulated acquisition times.
The evidence pipeline reuses the canonical EvidenceStore and source qualification
module. Byte-identical replay is not proof of actual market capture or immutable
historical source availability. Source rights, complete receipt clocks, independently
frozen protocol, actual product costs, and separately admitted scientific
observation remain unresolved. No production import, automatic trading,
collection, orders, capital, or automatic fallback. No change to gates or live authority.
Prior evidence: issue #60 comments 7653555666, 7653676904, 7653744893, 7653970116.
