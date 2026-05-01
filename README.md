# restaurant-revenue-cost-trends

Simple weekly view of revenue and cost trends for a single restaurant.
Loads mock data and renders four charts: revenue with rolling average,
stacked cost composition, profit margin over time, and each cost as a %
of revenue. The headline insight in the mock data is a gradual rise in
labor cost as a share of revenue.

Built as an early prototype for Forkast.

## Run it

```bash
pip install -r requirements.txt
jupyter notebook trends.ipynb
```

Then run the cells top to bottom.

## Files

- `sample_data.csv` — 52 weeks of mock weekly P&L for "Mock Bistro"
- `trends.ipynb` — analysis notebook
- `generate_data.py` — script that produces `sample_data.csv` (deterministic; seed 42)

## Regenerating the mock data

```bash
python3 generate_data.py
```
