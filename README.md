# Agentic DevOps + Banking Fraud Investigation Demo

This repository combines two related projects:

1. **Banking Fraud Investigation** (`banking-app/`): a Streamlit dashboard, FastAPI service, synthetic transaction dataset, and ML-based fraud-risk demonstration.
2. **Agentic DevOps Platform** (`agents/`, `workflows/`, `tools/`): a multi-specialist orchestration demo that inspects, checks, builds, deploys, and monitors the banking application using controlled Python tools.

The banking application is the workload. The Agentic DevOps platform is the deployment assistant.

## Architecture

- `banking-app/`: application source, data, model, API, and Dockerfiles.
- `agents/`: LLM client and specialist-agent prompts/logic. The supplied client currently targets local Ollama.
- `workflows/`: deterministic orchestration of specialist reviews and deployment stages.
- `tools/`: fixed, allowlisted project operations. The LLM does not receive unrestricted shell access.
- `policies/`: deployment policy configuration.
- `docker-compose.yml`: runs the Streamlit dashboard and FastAPI service.

## Local prerequisites

- Python 3.11+
- Docker Engine/Desktop with Docker Compose
- Ollama only if you want LLM-backed specialist commentary (see below)

## Run the banking application with Docker

From the repository root:

```bash
docker compose up -d --build
docker compose ps
```

- Streamlit: http://localhost:8501
- FastAPI docs: http://localhost:8000/docs
- API health: http://localhost:8000/health

Stop it with:

```bash
docker compose down
```

## Run the Agentic DevOps workflow

Create a Python 3.11 virtual environment and install the root requirements:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Then run:

```bash
python cli.py inspect
python cli.py preflight
python cli.py build
python cli.py deploy --approve
python cli.py status
python cli.py health
```

`deploy --approve` is an explicit human approval gate. `python cli.py stop` stops the Compose deployment.

## LLM configuration

The current specialist-agent client is Ollama-specific. Install/run Ollama and pull a model such as `llama3.2:3b`, then configure `OLLAMA_MODEL` if needed. Without Ollama, the deployment tooling can still be demonstrated, but specialist commentary will use its fallback behavior. A Bedrock integration is a separate change and is not included in this ZIP.

## Important demo limitations

- The workflow uses a deterministic stage sequence; agents interpret evidence rather than independently controlling arbitrary infrastructure actions.
- Testing currently includes Python compilation checks, not a comprehensive automated test suite.
- Security scans are advisory and require Trivy and pip-audit to be installed; a missing scanner is not a clean scan.
- Banking data and policy are synthetic. This is an educational demonstration, not a production banking fraud system.
- Do not expose the demo publicly or use real customer data. Restrict network access and use least-privilege credentials.
