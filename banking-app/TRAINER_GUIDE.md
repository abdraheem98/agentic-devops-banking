# Trainer Guide — 15-minute walkthrough script

## Opening (2 minutes)
"Imagine a customer normally spends around ₹1,200 in Chennai. A ₹2.5 lakh transaction
appears from London. Our ML model estimates risk. The investigation agent gathers evidence
and prepares a report. It does not block the account."

## ML layer (3 minutes)
Show the input fields and model prediction. Explain the generated synthetic dataset,
features, train/test split, Random Forest, fraud probability, risk band, and model metadata.
Emphasize that a probability is not proof and the synthetic score is not production-calibrated.

## Agent layer (5 minutes)
Click the investigation button. Expand each tool trace:
1. get_customer_profile — obtains a minimal synthetic profile.
2. get_transaction_history — retrieves recent synthetic activity.
3. search_banking_policy — retrieves illustrative policy paragraphs.
4. generate_investigation_report — combines model output and evidence.

Explain: tools are callable functions; orchestration decides the sequence; observations
from tools are passed into the next step; traces make execution inspectable.

Be transparent: this local no-credentials build uses a deterministic workflow planner,
not an LLM. It is a fast architecture demonstration. A true LLM agent would use a model
runtime such as Strands Agents with Amazon Bedrock or a locally hosted LLM.

## MLOps / AgentOps (3 minutes)
Show model metadata: model version, training timestamp, dataset sizes, ROC-AUC,
precision, recall, F1, confusion matrix. Then show `monitoring/agent_traces.jsonl`.
Explain model lifecycle vs agent lifecycle: prompt/tool versioning, tool failure rate,
task success, latency, cost, safety and evaluation.

## Governance (2 minutes)
Show the simulated human review. Explain that an agent may recommend escalation but
cannot freeze an account or transfer funds. Production tools require identity, authorization,
least privilege, audit, data minimization, and human approval.

## Closing (1 minute)
"ML detects a pattern; the agent coordinates investigation; MLOps and AgentOps make
the system measurable, repeatable, and governable."
