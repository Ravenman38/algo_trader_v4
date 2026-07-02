# AlgoTrader v4 — Stock-Only Research System

This version is organized around one command runner: `run.py`.
It keeps the project stock-only and removes unused crypto, FX, insider, and congressional-trading pieces.

## What this version includes

- Stock screener for 5-day / 5% upside candidates
- Order generator with:
  - 100% total cost cap
  - IBKR-style commission estimate: `$0.005/share`, `$1 minimum`
  - 2% minimum position size
  - 15% maximum position size
- Portfolio backtest
- SPY benchmark report
- 2018+ year/regime period analysis
- ML probability model training
- Heuristic vs ML model comparison with visual HTML reports

## Colab quick start

```python
%cd /content
!rm -rf algo_trader_v4
!git clone https://github.com/Ravenman38/algo_trader_v4.git
%cd /content/algo_trader_v4
!pip install -q -r requirements.txt
!python run.py all
```

After it finishes, open:

```text
period_analysis_report.html
```

from the Colab file sidebar.

## Commands

```bash
python run.py screener
python run.py orders
python run.py portfolio
python run.py benchmark
python run.py period
python run.py report
python run.py train-ml
python run.py compare-models
python run.py all
```

## Recommended validation workflow

Run the 2018+ period report:

```bash
python run.py report
```

Then run the ML probability model comparison:

```bash
python run.py train-ml
python run.py compare-models
```

Important outputs:

```text
period_analysis_report.html
model_comparison_report.html
portfolio_backtest_summary.csv
probability_model_summary.csv
model_comparison_summary.csv
```

## Important caution

This is a research system, not financial advice. Before using real capital, validate:

- no look-ahead bias
- realistic next-day execution
- slippage and bid/ask spread
- survivorship bias
- performance across different market regimes
- paper-trading performance
