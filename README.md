# Bootstrap & Monte Carlo Simulation

> One toolbox — resampling and simulation — applied across social science, operations, and financial risk.

## Overview

When you can't rely on a clean closed-form formula, **simulation** lets you answer the question anyway. This project applies bootstrapping and Monte Carlo methods to three distinct domains, each with a concrete decision attached.

## Contents

**Part 1 — Bootstrap confidence intervals.** Using a survey of student social-media behavior (`Students Social Media Addiction.csv`, 705 rows), I estimate the difference in average daily usage between students who say social media hurts their academics and those who don't, via **5,000 bootstrap resamples**, and report a 95% confidence interval.

**Part 2 — Operations Monte Carlo.** A stochastic simulation of a service system that models arrivals and service times to estimate **average waiting time (15.07 min), daily throughput (20.16 patients/day), and overtime (19.11 min)** — and how those degrade under a higher-demand scenario (~60/day).

**Part 3 — Financial Monte Carlo.** Simulating Pfizer (PFE) return paths to quantify downside risk:

| Metric | 90% | 95% |
|--------|-----|-----|
| Value-at-Risk (rate) | −12.3% | **−10.6%** |
| Expected Shortfall (rate) | −15.0% | **−13.3%** |
| VaR (dollar, $10k position) | −$2,460 | **−$1,061** |

## Why it matters

Bootstrapping shows how to put honest uncertainty bounds on an estimate; the operations sim turns randomness into staffing/capacity insight; the financial sim expresses risk in the language decision-makers use (VaR/ES, in dollars).

## Repository structure

```
bootstrap-montecarlo-simulation/
├── bootstrap_montecarlo_simulation.ipynb
├── sampling.py                # bootstrap / simulation helper functions
├── data/
│   ├── Students Social Media Addiction.csv
│   ├── pfe_data.csv
│   └── financials.csv
├── requirements.txt
└── README.md
```

## How to run

```bash
pip install -r requirements.txt
jupyter notebook bootstrap_montecarlo_simulation.ipynb
```
*(The Pfizer price pull uses `yfinance`; a saved copy is included in `data/pfe_data.csv` for offline runs.)*

## Tech stack

Python · NumPy · pandas · SciPy · Matplotlib · yfinance

---
*Analytical project by Anchor Miao (Ching-Hung Miao), USC Marshall MSBA.*
