"""Command-line entry point."""
from __future__ import annotations
import argparse, json, time
from pathlib import Path
import pandas as pd
from .data import generate_orders, validate_orders
from .analysis import analyze_orders

def load_config(path: str) -> dict:
    try:
        with open(path, encoding="utf-8") as handle:
            config = json.load(handle)
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Could not load configuration '{path}': {exc}") from exc
    return config

def run(records: int | None = None, input_csv: str | None = None,
        config_path: str = "config.json", output_dir: str | None = None) -> dict:
    started = time.perf_counter()
    config = load_config(config_path)
    output = Path(output_dir or config.get("output_dir", "output"))
    output.mkdir(parents=True, exist_ok=True)
    if input_csv:
        df = pd.read_csv(input_csv)
    else:
        df = generate_orders(records or int(config.get("default_records", 25_000)),
                             int(config.get("random_seed", 42)))
    df = validate_orders(df)
    metrics, summary = analyze_orders(
        df, float(config.get("test_size", 0.2)),
        int(config.get("random_seed", 42)),
        float(config.get("anomaly_zscore_threshold", 3.0))
    )
    elapsed = time.perf_counter() - started
    metrics["elapsed_seconds"] = round(elapsed, 3)
    df.to_csv(output / "validated_orders.csv", index=False)
    summary.to_csv(output / "delivery_summary.csv", index=False)
    with open(output / "metrics.json", "w", encoding="utf-8") as handle:
        json.dump(metrics, handle, indent=2)
    print("FOOD DELIVERY TRACKER — RUN COMPLETE")
    for key, value in metrics.items():
        print(f"{key}: {value}")
    print(f"Outputs saved to: {output.resolve()}")
    return metrics

def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze food delivery orders.")
    parser.add_argument("--records", type=int, help="Synthetic records to generate (default: config value).")
    parser.add_argument("--input", help="Optional input CSV file.")
    parser.add_argument("--config", default="config.json", help="JSON settings file.")
    parser.add_argument("--output", help="Output directory.")
    args = parser.parse_args()
    try:
        run(args.records, args.input, args.config, args.output)
    except (ValueError, TypeError, OSError, KeyError) as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
