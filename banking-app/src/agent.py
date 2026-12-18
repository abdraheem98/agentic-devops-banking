from datetime import datetime, timezone
import json
from pathlib import Path
from .data import ROOT
from .agent_tools import (
    get_customer_profile, get_transaction_history,
    search_banking_policy, generate_investigation_report
)

LOG_PATH = ROOT / "monitoring" / "agent_traces.jsonl"

class BankingInvestigationAgent:
    """
    Local, deterministic tool-orchestration agent for a no-credentials demo.
    It demonstrates the agent loop and tool boundaries, but does not use an LLM
    to autonomously reason. Replace the planner with Strands/Bedrock when available.
    """
    def __init__(self):
        self.trace = []

    def _call_tool(self, name, fn, *args):
        started = datetime.now(timezone.utc).isoformat()
        result = fn(*args)
        self.trace.append({
            "tool": name, "started_at": started,
            "status": "success", "result_summary": str(result)[:180]
        })
        return result

    def investigate(self, transaction: dict, prediction: dict) -> dict:
        self.trace = []
        customer_id = transaction["customer_id"]
        profile = self._call_tool("get_customer_profile", get_customer_profile, customer_id)
        history = self._call_tool("get_transaction_history", get_transaction_history, customer_id)
        policy_query = f'{prediction["risk_level"]} fraud unusual amount location human review'
        policy = self._call_tool("search_banking_policy", search_banking_policy, policy_query)
        report = self._call_tool(
            "generate_investigation_report", generate_investigation_report,
            transaction, prediction, profile, history, policy
        )
        record = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "transaction_id": transaction["transaction_id"],
            "risk_level": prediction["risk_level"],
            "tool_calls": self.trace,
            "final_status": "completed"
        }
        LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
        with LOG_PATH.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record) + "\n")
        report["agent_trace"] = self.trace
        return report
