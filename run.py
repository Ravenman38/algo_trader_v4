#!/usr/bin/env python3
"""
AlgoTrader v4 unified command runner.

Examples:
  python run.py screener        # rank today's candidates
  python run.py orders          # generate today's orders
  python run.py portfolio       # run portfolio backtest
  python run.py benchmark       # compare last portfolio backtest to SPY
  python run.py period          # 2018+ strategy vs SPY regime/year analysis
  python run.py train-ml        # train ML probability model
  python run.py compare-models  # compare heuristic vs ML model visually
  python run.py report          # run 2018+ period report
  python run.py all             # screener + orders + 2018+ report
"""

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PY = sys.executable


def run_cmd(args: list[str]) -> int:
    print("\n" + "=" * 78)
    print("RUN:", " ".join(args))
    print("=" * 78)
    return subprocess.call(args, cwd=str(ROOT))


def require_file(path: str, message: str) -> bool:
    if not (ROOT / path).exists():
        print(f"\nMissing required file: {path}")
        print(message)
        return False
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="AlgoTrader v4 unified runner")
    parser.add_argument(
        "command",
        choices=[
            "screener",
            "orders",
            "portfolio",
            "benchmark",
            "period",
            "report",
            "train-ml",
            "compare-models",
            "all",
        ],
    )
    parser.add_argument("--start", default="2018-01-01", help="ML training start date")
    parser.add_argument("--model", default="gbdt", choices=["gbdt", "logistic"], help="ML model type")
    args = parser.parse_args()

    if args.command == "screener":
        return run_cmd([PY, "screener_5pct.py"])

    if args.command == "orders":
        if not require_file("screener_results.csv", "Run: python run.py screener"):
            return 1
        return run_cmd([PY, "generate_orders.py"])

    if args.command == "portfolio":
        return run_cmd([PY, "run_portfolio_backtest.py"])

    if args.command == "benchmark":
        if not require_file("portfolio_backtest_equity.csv", "Run: python run.py portfolio"):
            return 1
        return run_cmd([PY, "run_benchmark_report.py"])

    if args.command in {"period", "report"}:
        return run_cmd([PY, "run_2018_period_analysis.py"])

    if args.command == "train-ml":
        return run_cmd([PY, "train_probability_model.py", "--start", args.start, "--model", args.model])

    if args.command == "compare-models":
        ok = True
        ok &= require_file("probability_training_dataset.csv", "Run: python run.py train-ml")
        ok &= require_file("ml_probability_predictions.csv", "Run: python run.py train-ml")
        if not ok:
            return 1
        return run_cmd([PY, "run_model_comparison.py"])

    if args.command == "all":
        steps = [
            [PY, "screener_5pct.py"],
            [PY, "generate_orders.py"],
            [PY, "run_2018_period_analysis.py"],
        ]
        for step in steps:
            rc = run_cmd(step)
            if rc != 0:
                return rc
        print("\nDone. Open period_analysis_report.html for the full visual report.")
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
