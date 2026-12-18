# Agentic DevOps — Banking Fraud Application

Local multi-agent classroom demo. Specialist agents use Ollama to interpret evidence. Python tools perform fixed, allowlisted operations; the LLM never executes shell commands. Deployment requires explicit `--approve`.

## Prerequisites
- Docker Desktop running (Compose v2)
- Python 3.11
- Ollama installed and running

## Ollama
```powershell
ollama pull llama3.2:3b
ollama list
```
Ollama API default: http://localhost:11434. Set `OLLAMA_MODEL` if you use another downloaded model.

## Python setup (PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run workflow
Ensure Docker Desktop and Ollama are running, then:
```powershell
python cli.py inspect
python cli.py preflight
python cli.py build
python cli.py deploy --approve
python cli.py status
python cli.py health
```
Open dashboard http://localhost:8501, API docs http://localhost:8000/docs. Stop with `python cli.py stop`.

## Agents
Orchestrator coordinates Code Analysis, Testing, Security, Build, Deployment and Monitoring agents. Their reviews are LLM-generated from evidence. Tools execute fixed operations: file checks, Python compile checks, optional Trivy/pip-audit, Docker build/Compose, and fixed localhost health checks. Trace output is written to `agent_traces.jsonl`.

## Limitations and safety
Testing currently means Python compilation checks, not comprehensive pytest coverage. Missing scanners are reported unavailable, not clean. Security results are advisory in this demo. The orchestrator and stage gates are deterministic; LLM agents interpret evidence, they do not autonomously decide or run arbitrary commands. This is not production-ready and must never connect to live banking systems. Production needs least privilege, authenticated CI/CD, signed images, SBOM, mandatory security gates, secrets management, audit retention, tested rollback, and human approvals.
