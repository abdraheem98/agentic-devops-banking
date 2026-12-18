import argparse,json
from workflows.orchestrator import Orchestrator
from tools import project_tools as t
def show(x):print(json.dumps(x,indent=2,ensure_ascii=False))
p=argparse.ArgumentParser();p.add_argument("action",choices=["inspect","preflight","build","deploy","status","health","stop"]);p.add_argument("--approve",action="store_true");a=p.parse_args()
if a.action=="inspect":show(t.inspect())
elif a.action=="preflight":show(Orchestrator().preflight())
elif a.action=="build":show(Orchestrator().build())
elif a.action=="deploy":
    if not a.approve: print("BLOCKED: rerun with --approve after reviewing results"); raise SystemExit(2)
    show(Orchestrator().deploy(True))
elif a.action=="status":show(t.status())
elif a.action=="health":show(t.health())
elif a.action=="stop":show(t.stop())
