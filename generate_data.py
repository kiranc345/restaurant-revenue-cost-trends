"""Generate mock weekly P&L data for one fictional restaurant ('Mock Bistro').

Produces sample_data.csv with 52 weekly rows. The data is intentionally shaped
to tell a story:

  - Revenue: ~$45k/wk base, mild seasonality (summer dip, holiday lift),
    slight upward drift.
  - Food cost: ~30% of revenue + noise.
  - Labor cost: drifts from ~28% to ~32% of revenue across the year
    ("labor creep" — the headline insight the notebook surfaces).
  - Rent: flat ~$7k/wk.
  - Utilities: ~$1.5k/wk with slight summer/winter bumps (AC and heating).
"""
from __future__ import annotations

import csv
from datetime import date, timedelta
import math
import random

RNG = random.Random(42)
WEEKS = 52
START = date(2025, 5, 5)  # first Monday; week_ending is the following Sunday


def seasonality(week_idx: int) -> float:
    """Return a multiplier centered at 1.0 with a yearly cycle.

    Summer (weeks ~10-18) dips slightly; Nov-Dec (weeks ~30-38) lifts.
    """
    # phase: 0 at start, 2*pi at week 52
    phase = 2 * math.pi * week_idx / 52
    # negative cosine peaks late in the year (holiday lift), troughs mid-year
    return 1.0 + 0.10 * (-math.cos(phase + 0.4))


def labor_pct(week_idx: int) -> float:
    """Labor as fraction of revenue: drifts 0.28 -> 0.32 across the year."""
    return 0.28 + (0.04 * week_idx / (WEEKS - 1))


def utilities(week_idx: int) -> float:
    """Utilities baseline ~1500/wk with summer + winter bumps."""
    phase = 2 * math.pi * week_idx / 52
    # double bump: summer cooling and winter heating
    bump = 200 * abs(math.sin(phase))
    return 1500 + bump + RNG.uniform(-80, 80)


def main() -> None:
    rows = []
    for i in range(WEEKS):
        week_ending = START + timedelta(days=6 + 7 * i)
        drift = 1.0 + 0.04 * i / (WEEKS - 1)  # +4% over the year
        revenue = 45_000 * seasonality(i) * drift * RNG.uniform(0.96, 1.04)
        food_cost = revenue * RNG.uniform(0.28, 0.32)
        labor_cost = revenue * labor_pct(i) * RNG.uniform(0.97, 1.03)
        rent = 7_000.0
        utils = utilities(i)
        rows.append({
            "week_ending": week_ending.isoformat(),
            "revenue": round(revenue, 2),
            "food_cost": round(food_cost, 2),
            "labor_cost": round(labor_cost, 2),
            "rent": round(rent, 2),
            "utilities": round(utils, 2),
        })

    with open("sample_data.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote sample_data.csv with {len(rows)} rows")


if __name__ == "__main__":
    main()
