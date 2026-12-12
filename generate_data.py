"""Generate reproducible synthetic PesaPap-style teaching data (seed 77)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "data" / "raw"
OUT.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(77)

users = pd.DataFrame({
    "user_id": range(1, 3001),
    "signup_date": (pd.Timestamp("2026-01-01") + pd.to_timedelta(rng.integers(0,120,3000), unit="D")).strftime("%Y-%m-%d"),
    "county": rng.choice(["Nairobi","Mombasa","Kisumu","Nakuru","Eldoret"], 3000),
    "acquisition_channel": rng.choice(["Referral","Social","Agent","Search"], 3000)
})
m = 12000
transactions = pd.DataFrame({
    "txn_id": range(1,m+1),
    "user_id": rng.integers(1,3001,m),
    "txn_date": (pd.Timestamp("2026-01-15") + pd.to_timedelta(rng.integers(0,150,m), unit="D")).strftime("%Y-%m-%d"),
    "product": rng.choice(["Airtime","Bill Pay","Send Money","Merchant Pay"],m,p=[.30,.20,.35,.15]),
    "amount": rng.lognormal(6.8,.9,m).round(0)
})
experiment = pd.DataFrame({"user_id":range(1,3001),"group":rng.choice(["A","B"],3000)})
is_b = experiment["group"].eq("B")
experiment["converted"] = np.where(is_b, rng.random(3000)<.14, rng.random(3000)<.11).astype(int)
users.to_csv(OUT/"users.csv",index=False)
transactions.to_csv(OUT/"transactions.csv",index=False)
experiment.to_csv(OUT/"experiment.csv",index=False)
print(f"Wrote {len(users):,} users, {len(transactions):,} transactions, {len(experiment):,} experiment assignments to {OUT}")
