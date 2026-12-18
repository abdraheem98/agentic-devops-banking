# Banking AI Fraud Investigation — Local Demo

A runnable, synthetic-data classroom project showing how a traditional fraud ML model
can feed a tool-using investigation workflow, with simple MLOps/AgentOps visibility.

## Important scope note

This project runs without cloud credentials or an external LLM. The investigation agent
uses a deterministic local planner that invokes Python tools. This demonstrates the
agent architecture (orchestration, tools, observations, trace, report, human-review gate),
but it is **not an LLM-powered autonomous reasoning agent**. Do not describe it as one.
A Strands Agents + Amazon Bedrock adapter can replace the local planner later.

All data and policies are synthetic and illustrative. This is not a real fraud model,
banking policy, compliance implementation, or production-ready banking system.

## Requirements

- Python 3.10–3.12 recommended
- VS Code or another terminal
- Internet connection for installing Python packages

## Windows PowerShell setup

```powershell
cd banking-ai-fraud
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If `py -3.11` is unavailable, use `python -m venv .venv` with an installed supported
Python version. If PowerShell blocks activation, run:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
then activate again.

## macOS / Linux

```bash
cd banking-ai-fraud
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

The browser opens the app, usually at http://localhost:8501. First startup generates
`data/transactions.csv` and trains `models/fraud_model.joblib`.

## Recommended demo input

- Transaction ID: TXN1001
- Customer ID: CUST1001
- Amount: 250000
- Transaction location: London
- Customer normal location: Chennai
- Average transaction: 1200
- Transaction hour: 2
- Transactions in last hour: 5

Click **Run fraud prediction + investigate**. Show the model score, the agent's four
tool calls, retrieved policy excerpt, report, and simulated human-review control.

The score is model-generated and can vary slightly with package/runtime versions. It is
not hardcoded to 94%. The demo risk bands use illustrative thresholds (HIGH >= 0.30,
MEDIUM >= 0.15) to make the workflow easy to demonstrate; these are not banking thresholds.

## Optional REST API

In another terminal with the virtual environment activated:

```bash
uvicorn api:app --reload
```

Open http://127.0.0.1:8000/docs and try POST `/investigate` with:

```json
{
  "transaction_id": "TXN1001",
  "customer_id": "CUST1001",
  "amount": 250000,
  "location": "London",
  "home_location": "Chennai",
  "average_amount": 1200,
  "hour": 2,
  "transactions_last_hour": 5
}
```

## What to explain

1. **ML:** Scikit-learn trains a Random Forest classifier from synthetic historical transactions.
2. **Serving:** The app calls the saved model to obtain a fraud probability and risk band.
3. **Agent orchestration:** The local agent calls profile, transaction history, policy lookup,
   and report-generation tools.
4. **RAG concept:** The policy lookup retrieves relevant paragraphs from a local policy text file.
   This is a simple keyword retrieval demonstration, not embedding-based vector RAG.
5. **Human in the loop:** High-risk recommendations require a simulated human review.
6. **MLOps:** Model metadata captures version, training time, train/test sizes, ROC-AUC,
   precision, recall, F1 and confusion matrix.
7. **AgentOps:** Each tool call is traced to `monitoring/agent_traces.jsonl`.

## Troubleshooting

- `streamlit is not recognized`: activate `.venv`, then run `python -m streamlit run app.py`.
- `ModuleNotFoundError`: verify the project root is the current directory and reinstall requirements.
- Python version/build errors: use Python 3.11 and recreate the virtual environment.
- Port in use: `streamlit run app.py --server.port 8502`.
- Reset model/data: stop the app, delete `models/` and `data/transactions.csv`, then restart.

## Production architecture discussion (not implemented here)

For a real environment, consider an approved data platform, access-controlled service APIs,
a calibrated and independently validated fraud model, model registry and deployment pipeline,
embedding-based RAG with source citations, an LLM agent runtime, tool-level authorization,
secrets management, encryption, audit retention, red-team testing, model/agent evaluations,
and explicit human approval for sensitive actions. Never connect this demo to live accounts.
