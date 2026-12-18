from pathlib import Path
from .data import ROOT

# Entirely synthetic in-memory records for a safe classroom demonstration.
CUSTOMERS = {
    "CUST1001": {
        "customer_id": "CUST1001",
        "account_type": "Savings",
        "home_location": "Chennai",
        "average_amount": 1200,
        "customer_since": "2019-06",
        "recent_transactions": [
            {"id": "TX9001", "amount": 850, "location": "Chennai", "status": "SETTLED"},
            {"id": "TX9002", "amount": 1450, "location": "Chennai", "status": "SETTLED"},
            {"id": "TX9003", "amount": 1100, "location": "Chennai", "status": "SETTLED"},
        ],
    }
}

def get_customer_profile(customer_id: str) -> dict:
    """Tool: retrieve a minimal synthetic customer profile."""
    return CUSTOMERS.get(customer_id, {"customer_id": customer_id, "message": "No synthetic profile found"})

def get_transaction_history(customer_id: str) -> list:
    """Tool: retrieve synthetic recent transaction history."""
    profile = CUSTOMERS.get(customer_id)
    return profile["recent_transactions"] if profile else []

def search_banking_policy(query: str) -> str:
    """Tool: retrieve relevant lines from the illustrative policy file."""
    path = ROOT / "data" / "banking_policies.txt"
    text = path.read_text(encoding="utf-8")
    terms = [t.lower() for t in query.split() if len(t) > 3]
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    matches = [p for p in paragraphs if any(term in p.lower() for term in terms)]
    return "\n\n".join(matches[:3]) if matches else (
        "No exact policy passage found. Refer to the full illustrative policy and escalate to a human reviewer."
    )

def generate_investigation_report(transaction: dict, prediction: dict,
                                  profile: dict, history: list, policy: str) -> dict:
    """Tool: assemble evidence into a structured investigation report."""
    observations = []
    if float(transaction["amount"]) >= max(float(transaction["average_amount"]) * 5, 10000):
        observations.append("Transaction amount is substantially above the supplied customer average.")
    if transaction["location"].lower() != transaction["home_location"].lower():
        observations.append("Transaction location differs from the supplied home location.")
    if int(transaction.get("transactions_last_hour", 1)) >= 4:
        observations.append("Elevated transaction velocity was supplied.")
    if not observations:
        observations.append("No configured anomaly rule was triggered; model score still requires interpretation.")

    return {
        "transaction_id": transaction["transaction_id"],
        "customer_id": transaction["customer_id"],
        "risk_level": prediction["risk_level"],
        "fraud_probability": prediction["fraud_probability"],
        "model_version": prediction["model_version"],
        "observed_facts": observations,
        "history_records_retrieved": len(history),
        "customer_profile_found": "message" not in profile,
        "policy_excerpt": policy[:900],
        "recommendation": "Escalate for authorized human review" if prediction["risk_level"] == "HIGH"
                          else "Continue according to approved monitoring procedure",
        "account_action": "NONE — this demo agent cannot change accounts",
        "human_approval_required": prediction["risk_level"] == "HIGH",
        "disclaimer": "Synthetic educational demonstration. Not a production fraud decision."
    }
