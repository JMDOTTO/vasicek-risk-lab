# Vasicek Interest Rate Risk Lab

This project explores the dynamics of the Vasicek short-rate model and applies it to a simple fixed-income risk simulation workflow.

The goal is to simulate short rate paths, derive bond prices from those simulated rates, and analyze the resulting profit and loss distribution using basic risk metrics.

---

## Model

The short rate follows the Vasicek process:

dr_t = κ(θ − r_t)dt + σ dW_t

where:

- κ controls the speed of mean reversion
- θ is the long-run mean level of interest rates
- σ represents volatility
- W_t is a Brownian motion

The model produces mean-reverting interest rate paths with normally distributed shocks.

---

## Project Structure
src/
vasicek.py # Vasicek Monte Carlo simulation
pricing.py # Simple bond pricing from simulated rates
risk_metrics.py # Historical VaR and Expected Shortfall
plotting.py # Visualization utilities

notebooks/
01_vasicek_model_dynamics.ipynb
02_vasicek_pricing.ipynb
README.md

---

## Workflow

The notebooks illustrate a simple fixed-income risk pipeline:

1. Simulate short-rate paths using the Vasicek model
2. Extract terminal interest rates
3. Convert simulated rates into bond prices
4. Compute the resulting PnL distribution
5. Estimate basic risk metrics such as Value-at-Risk (VaR) and Expected Shortfall (ES)

---

## Notebooks

### 01 — Vasicek Model Dynamics

Demonstrates the behavior of the Vasicek process under different initial conditions, highlighting the mean-reverting nature of the model and the distribution of terminal rates.

### 02 — Vasicek Pricing and PnL Analysis

Uses simulated terminal rates to derive bond prices via simple discounting, compute a PnL distribution, and estimate historical VaR and Expected Shortfall.

---

## Dependencies

The project relies on a minimal Python stack:

- numpy
- matplotlib
- jupyter

---

## Purpose

This repository is part of a broader effort to build small, modular fixed-income risk modeling tools in Python.