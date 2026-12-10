# Historical decision audit — frozen 2026-12-10 snapshot

Documentation only; no trading, code or governance authority change.

The manifest indexes 6,804 unique commits reachable within the observed 47-ref snapshot, not every unreachable historical object. 6,794 are reachable from the two pinned canonical heads; 10 more are from retired default tag (2), meta-audit note (1), ETF archive/PR55 (3), and PR62 (4). Each row has exact SHA, committer UTC, parents, title and scope membership. Unknown semantic and financial impact remain unknown by default. 7,416 internal parent links, 5 outside-parent references, zero cycles or parent-clock inversions verified by re-reading blobs. No claim that all diffs were read.

## Decision evidence recovered
- Discovery state a1db8fcce69afa19cec27f08a2c27076ebfe55ea: 56 project events, 27 matching code events, 29 additional project events. Chronological event chain is not economic causality. VIX v2 exploratory promotion only: 36 trades, $973.99 mean central and $823.99 stress, -$14,700 worst central trade; 95% gross cluster-bootstrap interval includes zero. No live edge.
- ETF pair archive 0f837ccf12cf83e10257291684bfe4918b1a1bb7, run 41946326758/job 126979325280: 701 overlapping bars, 28.369% of union, median absolute gap 2.1211 bp; indicative only. No executable bid/ask or borrow proof. Artifact 13378638122 previously published with 14-day retention; current listing empty.
- PR62 5602bf692a935a6595b3df2216e482c8f8014480, result blob ebc545e1e970c88f7bf0c219e2cdcfe3a009e469, run 44967938647/job 137041084530: sector MV final 14542.44 vs SPY 17296.43 from 5000 units at 25bp one-way; -2753.99 relative, not realized PNL. Historical sample exposed, drawdown differs; scientific edge NOT_PROVEN.
- SPF run 45517970155/job 138882224080: C1 Brier .097246 vs base .093151; FAIL_FROZEN_CANDIDATE. Volatility allocation run 45523020157/job 138899360496: 25bp CAGR 9.4427% vs risk-matched 10.1573%; drawdown -29.59% vs -45.26%; FAIL_FROZEN_EXPRESSION.
- TED runs 45520501631/job 138890834001 and 45520793969/job 138891814680: metadata access/coverage passed, 15 award records, 14 winner names and dates, 12 result values; no economic payoff test.
- Gold documentation at frozen project head: CPI clock correction, negative-core exploratory next-minute net +82.55 EUR on 14 simulated trials, 2026 subset -60.51 EUR, stress +21 EUR, uncertainty includes zero. Barrier scores worse than unconditional baseline at all stated thresholds. FOMC contemporaneous correlation not predictive proof: forward r=.0054 (p=.9734) and r=-.2390 (p=.1376). Simulated statement rule -101.39 EUR, combined +5.39 EUR but stress -78.30 EUR. Not rerun independently here; no realized PNL. New project commit after cut is separately unadjudicated.
- Exact idle-frontier commit title appears 1,911 times, including 1,440 commits across Oct 22–31 (144/day). These are not 1,911 research results; time and money wasted UNKNOWN. No new runtime tests performed.

## Resume
Use existing archive and cursor GENERATE_DOC_BUNDLE_0006; no second architecture or workflow. Link primary diff/test/run evidence to rows, separately mark decisions versus commits and actual costs versus counterfactual values. Do not treat 6,804 rows as 6,804 decisions or sum unlike economic measures.
