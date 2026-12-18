# Trainer Guide

1. Explain that agents coordinate DevOps work; Docker/CI tools perform deployment.
2. Show `agents/specialists.py`: role-specific agents.
3. Show `workflows/orchestrator.py`: ordered workflow and gates.
4. Show `tools/project_tools.py`: fixed allowlisted operations; no arbitrary LLM shell execution.
5. Run `python cli.py inspect`, then `preflight`, `build`.
6. Discuss scanner results and human approval. Run `python cli.py deploy --approve`.
7. Open localhost:8501 and localhost:8000/docs; run `health`, `status`, then `stop`.

Ask: Which component reasons? Which component executes? Why is deployment approval external to the LLM? What happens when tests fail? How would you add Kubernetes deployment, rollback, image signing and policy-as-code?

Scope: Ollama model reviews evidence. Workflow sequence is deterministic. Compile checks are not full tests. Security scanner absence is not a clean result.
