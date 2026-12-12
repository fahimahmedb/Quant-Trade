"""Run the eight bounded offline OR V3 synthetic suites in fresh processes.

From repo root: PYTHONPATH=.:src python -m research.edge_lab.discovery.experiments.or_forecast.run_checks
No network, source acquisition, outcome or trading activity. Requires numpy, scipy, arch.
"""
import re, subprocess, sys
from pathlib import Path

SUITES = {"test_candidate":34,"test_model_isolation":9,"test_excursion":26,
          "test_direction":20,"test_scoring":26,"test_historical_lineage":16,
          "test_variance_targets":16,"test_evidence_pipeline":21}

def main():
    total=0
    for name,n in SUITES.items():
        cmd=[sys.executable,"-m",__package__+".checks."+name]
        p=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
        print(p.stdout,end="");print(p.stderr,end="")
        print("TEST_EXIT",name,p.returncode,flush=True)
        if p.returncode!=0 or re.findall(r"^RESULT (\d+) ",p.stdout,re.M)!=[str(n)]:
            raise RuntimeError("suite failed or assertion count changed: "+name)
        total+=n
    print("INTEGRATED_ASSERTIONS",total,flush=True)

if __name__=="__main__":
    main()
