"""
Multi-Sectoral Priority Index — synthetic-data demonstration.

Shows the method behind integrating conflict, market, displacement and
service-coverage signals into a transparent, weighted priority score.
ALL data here is synthetic and generated in this file. No operational,
employer or beneficiary data is used.

Run:  python priority_index.py
Output: priority_index_synthetic.csv + a ranked table in the terminal.
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

# --- 1. Synthetic district-level signals (stand-ins for ACLED / WFP-VAM /
#        IOM-DTM / service-mapping feeds) -----------------------------------
districts = [f"District {chr(65 + i)}" for i in range(12)]
df = pd.DataFrame({
    "district": districts,
    "population": rng.integers(40_000, 320_000, 12),
    "conflict_events_90d": rng.integers(0, 65, 12),
    "market_price_change_pct": rng.normal(18, 14, 12).round(1),
    "displaced_people": rng.integers(500, 58_000, 12),
    "service_coverage_pct": rng.uniform(18, 92, 12).round(1),
})

# Derived signals
df["displaced_share_pct"] = (100 * df["displaced_people"] / df["population"]).round(1)
df["service_gap_pct"] = (100 - df["service_coverage_pct"]).round(1)

# --- 2. Normalise each signal to 0-1 (min-max), higher = greater need -----
def minmax(s: pd.Series) -> pd.Series:
    return (s - s.min()) / (s.max() - s.min())

signals = {
    "conflict": ("conflict_events_90d", 0.35),
    "displacement": ("displaced_share_pct", 0.25),
    "market_stress": ("market_price_change_pct", 0.20),
    "service_gap": ("service_gap_pct", 0.20),
}
assert abs(sum(w for _, w in signals.values()) - 1.0) < 1e-9

df["priority_score"] = sum(
    minmax(df[col]) * weight for col, weight in signals.values()
).round(3)

# --- 3. Rank and flag -------------------------------------------------------
df = df.sort_values("priority_score", ascending=False).reset_index(drop=True)
df["priority_rank"] = df.index + 1
df["priority_band"] = pd.cut(
    df["priority_score"], bins=[-0.01, 0.33, 0.66, 1.01],
    labels=["Monitor", "Elevated", "Priority"],
)

if __name__ == "__main__":
    cols = ["priority_rank", "district", "priority_score", "priority_band",
            "conflict_events_90d", "displaced_share_pct",
            "market_price_change_pct", "service_gap_pct"]
    print(df[cols].to_string(index=False))
    df.to_csv("priority_index_synthetic.csv", index=False)
    print("\nSaved priority_index_synthetic.csv (synthetic data only).")
