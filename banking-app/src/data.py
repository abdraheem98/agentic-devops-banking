from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_PATH = DATA_DIR / "transactions.csv"

LOCATIONS = ["Chennai", "Mumbai", "Bengaluru", "London", "Singapore", "Dubai"]

def generate_dataset(n: int = 2500, seed: int = 42) -> pd.DataFrame:
    """Generate synthetic transactions with learnable risk patterns."""
    rng = np.random.default_rng(seed)
    normal_locations = rng.choice(["Chennai", "Mumbai", "Bengaluru"], size=n)
    locations = normal_locations.copy()
    # Some transactions occur in a different country/city.
    travel = rng.random(n) < 0.13
    locations[travel] = rng.choice(["London", "Singapore", "Dubai"], size=travel.sum())
    avg_amount = np.clip(rng.lognormal(mean=7.0, sigma=0.8, size=n), 100, 25000)
    amount_multiplier = rng.lognormal(mean=0.0, sigma=0.65, size=n)
    amounts = np.clip(avg_amount * amount_multiplier, 100, 400000)
    hours = rng.integers(0, 24, size=n)
    velocity = rng.poisson(lam=1.3, size=n)
    location_mismatch = (locations != normal_locations).astype(int)

    # Synthetic label mechanism. This is intentionally learnable and not a real fraud model.
    logit = (
        -4.0
        + 2.6 * location_mismatch
        + 2.4 * (amounts / avg_amount > 5)
        + 1.0 * (hours < 5)
        + 1.0 * (velocity >= 4)
    )
    probs = 1 / (1 + np.exp(-logit))
    labels = rng.binomial(1, probs)

    df = pd.DataFrame({
        "transaction_id": [f"TX{100000+i}" for i in range(n)],
        "customer_id": [f"CUST{1000+rng.integers(0, 250)}" for _ in range(n)],
        "amount": amounts.round(2),
        "location": locations,
        "home_location": normal_locations,
        "average_amount": avg_amount.round(2),
        "amount_to_average_ratio": (amounts / avg_amount).round(3),
        "hour": hours,
        "transactions_last_hour": velocity,
        "fraud_label": labels,
    })
    return df

def ensure_dataset() -> pd.DataFrame:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DATA_PATH.exists():
        generate_dataset().to_csv(DATA_PATH, index=False)
    return pd.read_csv(DATA_PATH)
