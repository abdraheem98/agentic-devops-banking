from pathlib import Path
import subprocess,sys,urllib.request
ROOT=Path(__file__).resolve().parents[1]; APP=ROOT/"banking-app"; COMPOSE=ROOT/"docker-compose.yml"
def run(args,cwd=ROOT,timeout=300):
    try:
        p=subprocess.run(args,cwd=str(cwd),capture_output=True,text=True,timeout=timeout)
        return {"command":" ".join(args),"returncode":p.returncode,"stdout":p.stdout[-4000:],"stderr":p.stderr[-3000:]}
    except FileNotFoundError as e: return {"returncode":127,"stdout":"","stderr":str(e)}
    except subprocess.TimeoutExpired: return {"returncode":124,"stdout":"","stderr":"Timed out"}
def inspect():
    fs=["app.py","api.py","requirements.txt","src/model.py","src/agent.py"]
    found={f:(APP/f).exists() for f in fs}; return {"files":found,"ready":all(found.values())}
def test():
    r=run([sys.executable,"-m","compileall","-q","app.py","api.py","src"],APP); return {"compile":r,"passed":r["returncode"]==0}
def scan():
    a=run(["trivy","fs","--severity","CRITICAL,HIGH","--exit-code","0","."],ROOT,240)
    b=run([sys.executable,"-m","pip_audit","-r","banking-app/requirements.txt"],ROOT,240)
    return {"trivy":a,"pip_audit":b,"note":"Missing scanners are unavailable, not a clean scan."}
def build(): return run(["docker","build","-t","banking-fraud-demo:local","-f",str(APP/"Dockerfile"),str(APP)],timeout=600)
def deploy(): return run(["docker","compose","-p","banking-demo","-f",str(COMPOSE),"up","-d","--build"],timeout=600)
def status(): return run(["docker","compose","-p","banking-demo","-f",str(COMPOSE),"ps"],timeout=60)
def health():
    try:
        with urllib.request.urlopen("http://127.0.0.1:8501/_stcore/health",timeout=5) as r: return {"ok":200<=r.status<300,"status":r.status}
    except Exception as e: return {"ok":False,"error":str(e)}
def stop(): return run(["docker","compose","-p","banking-demo","-f",str(COMPOSE),"down"],timeout=180)
