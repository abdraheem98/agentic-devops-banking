"""Optional REST API for the same local demo: uvicorn api:app --reload"""
from pathlib import Path
import sys
from fastapi import FastAPI
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.model import predict_transaction
from src.agent import BankingInvestigationAgent

app = FastAPI(title="Banking Fraud Demo API", version="1.0.0")

class Transaction(BaseModel):
    transaction_id: str
    customer_id: str = "CUST1001"
    amount: float = Field(gt=0)
    location: str
    home_location: str
    average_amount: float = Field(gt=0)
    hour: int = Field(default=12, ge=0, le=23)
    transactions_last_hour: int = Field(default=1, ge=0)

@app.get("/health")
def health():
    return {"status": "ok", "mode": "synthetic-demo"}

@app.post("/investigate")
def investigate(tx: Transaction):
    transaction = tx.model_dump()
    prediction = predict_transaction(transaction)
    report = BankingInvestigationAgent().investigate(transaction, prediction)
    return {"prediction": prediction, "investigation": report}
