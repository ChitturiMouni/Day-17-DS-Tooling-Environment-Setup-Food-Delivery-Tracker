# Design notes
## Architecture
`CLI -> configuration -> data generation/CSV input -> validation -> feature preprocessing -> regression model -> metrics and CSV/JSON reports`.

## Decisions and trade-offs
- Synthetic data makes the project reproducible and safe to run without customer data; it does not represent real operational distributions.
- Linear regression is explainable and fast for a tooling exercise; tree-based models may capture nonlinear traffic and weather effects better.
- One-hot encoding handles categorical traffic/weather fields; StandardScaler standardizes numeric fields.
- The 80/20 split provides a simple holdout evaluation. Real deployment should use time-based validation to avoid temporal leakage.
- SciPy z-scores flag unusually high/low delivery-time observations; operational anomaly review should use business-specific thresholds.
- CSV and JSON outputs are easy to inspect, but a production tracker would normally persist events in a database.
