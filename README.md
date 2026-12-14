# Food Delivery Tracker — Day 17

A reproducible data-tooling project that validates food delivery records, summarizes delivery performance, trains a baseline delivery-time prediction model, flags unusual delivery times, and reports runtime.

## Environment
Python 3.10+ recommended. The environment uses **pandas, NumPy, SciPy, and scikit-learn**.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

## One-command run
After installing dependencies, run from the project root:

```bash
python -m food_delivery_tracker
```

The default configuration generates and processes **25,000 records**. To choose a different size:

```bash
python -m food_delivery_tracker --records 25000
```

To analyze an existing CSV:

```bash
python -m food_delivery_tracker --input path/to/orders.csv
```

Use `--config config.json` and `--output output` to override settings/output location. Settings are kept outside source code in `config.json`.

## Workflow
1. Load external settings.
2. Generate deterministic synthetic orders or read a CSV.
3. Validate required columns, unique IDs, numeric values, ranges, and categories.
4. Scale numeric features and one-hot encode traffic/weather.
5. Train a Linear Regression baseline with an 80/20 split.
6. Calculate MAE, RMSE, R², delayed-order count, and SciPy z-score anomaly count.
7. Save validated data, delivery summary, and metrics.

## Outputs
- `output/validated_orders.csv`
- `output/delivery_summary.csv`
- `output/metrics.json` (includes measured elapsed seconds)

## Tests
```bash
python -m unittest discover -s tests -v
```
Tests cover 25,000-record generation, deterministic output, invalid record counts, missing columns, duplicate IDs, invalid ratings, valid data, model metrics, and invalid split settings.

## CI
GitHub Actions runs the test suite and a 25,000-record smoke run on every push and pull request.

## Security and design
See [SECURITY.md](SECURITY.md) and [DESIGN_NOTES.md](DESIGN_NOTES.md) for validation, data handling, design choices, and trade-offs.

## Limitations
The dataset is synthetic and the model is a baseline, not a live ETA service. Production use requires real-world monitoring, time-based validation, database persistence, privacy controls, and model retraining.
