"""
CSV Stream Simulator
Project: IoT Network Intrusion Detection Using Machine Learning

This script replays a CSV dataset in batches and predicts whether each
network record is Normal (0) or Attack (1).

Before running:
1. Run all notebook cells and export model_bundle.joblib.
2. Keep model_bundle.joblib and this script in the same folder as the CSV.

Example:
    python CSV_Stream_Simulator_EN.py --csv "Network_dataset_1.csv" --batch-size 1000
"""

import argparse
from pathlib import Path
import joblib
import pandas as pd

UNUSED_COLUMNS = ["label", "type", "ts", "src_ip", "dst_ip", "http_referrer"]

def simulate_network_stream(csv_path, bundle_path, batch_size=1000):
    csv_path = Path(csv_path)
    bundle_path = Path(bundle_path)
    if not csv_path.is_file():
        raise FileNotFoundError(f"Dataset file not found: {csv_path}")
    if not bundle_path.is_file():
        raise FileNotFoundError(
            f"Model bundle not found: {bundle_path}. Run the notebook export cell first."
        )
    if batch_size < 1:
        raise ValueError("batch_size must be a positive integer.")

    bundle = joblib.load(bundle_path)
    preprocessor = bundle["preprocessor"]
    model = bundle["model"]

    total_normal = total_attacks = total_records = total_batches = 0
    print("CSV STREAM SIMULATION")
    print("---------------------")

    for batch_number, chunk in enumerate(
        pd.read_csv(csv_path, chunksize=batch_size, low_memory=False), start=1
    ):
        X_stream = chunk.drop(
            columns=[c for c in UNUSED_COLUMNS if c in chunk.columns],
            errors="ignore",
        )
        if "src_bytes" in X_stream.columns:
            X_stream["src_bytes"] = pd.to_numeric(
                X_stream["src_bytes"], errors="coerce"
            )

        predictions = model.predict(preprocessor.transform(X_stream))
        batch_normal = int((predictions == 0).sum())
        batch_attacks = int((predictions == 1).sum())

        total_normal += batch_normal
        total_attacks += batch_attacks
        total_records += len(predictions)
        total_batches += 1

        print(
            f"Batch {batch_number}: Records={len(predictions)}, "
            f"Normal={batch_normal}, Attacks={batch_attacks}"
        )

    print("\nSTREAM SIMULATION SUMMARY")
    print("-------------------------")
    print(f"Total Batches: {total_batches:,}")
    print(f"Total Records: {total_records:,}")
    print(f"Predicted Normal: {total_normal:,}")
    print(f"Predicted Attacks: {total_attacks:,}")

def main():
    parser = argparse.ArgumentParser(
        description="Replay a network CSV file as a batch-based stream."
    )
    parser.add_argument("--csv", default="Network_dataset_1.csv")
    parser.add_argument("--model-bundle", default="model_bundle.joblib")
    parser.add_argument("--batch-size", type=int, default=1000)
    args = parser.parse_args()
    simulate_network_stream(args.csv, args.model_bundle, args.batch_size)

if __name__ == "__main__":
    main()
