#!/usr/bin/env python3
"""
One-command entry point for Money Mule Ring Detector.
Usage:
  python main.py              # generate data + run Streamlit
  python main.py --generate   # only generate synthetic data
  python main.py --test       # run tests
"""

import argparse
import subprocess
import sys
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


def generate_data():
    from data.generate_transactions import generate_synthetic_transactions
    print("Generating synthetic transactions...")
    generate_synthetic_transactions(n_accounts=400, n_transactions=4000, n_fraud_rings=6)
    print("Done.")


def run_tests():
    print("Running tests...")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-v"],
        cwd=ROOT
    )
    sys.exit(result.returncode)


def run_app():
    data_path = os.path.join(ROOT, "data", "transactions.csv")
    if not os.path.exists(data_path):
        print("No data found. Generating...")
        generate_data()
    print("Launching Streamlit dashboard...")
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", "app/streamlit_app.py", "--server.headless", "true"],
        cwd=ROOT
    )


def main():
    parser = argparse.ArgumentParser(description="Money Mule Ring Detector")
    parser.add_argument("--generate", action="store_true", help="Generate synthetic data only")
    parser.add_argument("--test", action="store_true", help="Run unit tests")
    args = parser.parse_args()

    if args.generate:
        generate_data()
    elif args.test:
        run_tests()
    else:
        run_app()


if __name__ == "__main__":
    main()
