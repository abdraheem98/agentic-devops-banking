from pathlib import Path
from datetime import datetime,timezone
import json
from agents.specialists import CodeAgent,TestAgent,SecurityAgent,BuildAgent,DeployAgent,MonitorAgent
from tools import project_tools as t
ROOT=Path(__file__).resolve().parents[1]; TRACE=ROOT/"agent_traces.jsonl"
def log(x):
    x["time_utc"]=datetime.now(timezone.utc).isoformat()
    with TRACE.open("a",encoding="utf8") as f:f.write(json.dumps(x)+"\n")
class Orchestrator:
    def __init__(self): self.agents={"code":CodeAgent(),"test":TestAgent(),"security":SecurityAgent(),"build":BuildAgent(),"deploy":DeployAgent(),"monitor":MonitorAgent()}
    def review(self,key,evidence):
        result=self.agents[key].review(evidence); log({"agent":self.agents[key].name,"evidence":evidence,"review":result}); return result
    def preflight(self):
        out={"inspection":t.inspect()}; out["code_review"]=self.review("code",out["inspection"])
        out["tests"]=t.test(); out["test_review"]=self.review("test",out["tests"])
        if not out["tests"]["passed"]: out["blocked"]="compile checks failed"; return out
        out["security_scan"]=t.scan(); out["security_review"]=self.review("security",out["security_scan"])
        out["preflight_ready"]=True; log({"stage":"preflight","result":"complete"}); return out
    def build(self):
        r=t.build(); return {"build":r,"agent_review":self.review("build",r)}
    def deploy(self,approved):
        if not approved:return {"deployed":False,"reason":"Human approval required"}
        r=t.deploy(); review=self.review("deploy",r)
        if r["returncode"]!=0:return {"deployed":False,"deployment":r,"review":review}
        s=t.status(); h=t.health(); mr=self.review("monitor",{"status":s,"health":h}); log({"stage":"monitor","health":h})
        return {"deployed":True,"deployment":r,"status":s,"health":h,"monitor_review":mr}
