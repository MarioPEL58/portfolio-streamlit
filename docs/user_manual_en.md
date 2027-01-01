# Portfolio Analytics
## User Manual

Version 2.x

---

# Introduction

Portfolio Analytics is a platform for monitoring and analyzing financial portfolios.

Main features include:

- Portfolio position monitoring
- Performance analysis
- Dividend management
- Cash management
- Custom benchmarks
- Efficient Frontier optimization
- Monte Carlo simulations
- Custom portfolios built through formulas

---

# Excel File Structure

The application reads one or more Excel worksheets.

A demo Excel file can be downloaded from the Help page and customized with your own data.

The demo data can also be loaded directly to explore the application's features.

Below is the documentation of the supported worksheets and their optional and required columns.

## Operations

Main worksheet containing buy and sell transactions.

### Minimum Required Columns

| Column | Required |
|----------|----------|
| Date | Yes |
| Ticker | Yes |
| Quantity | Yes |
| Price | Yes |

### Supported Columns

- ID
- Broker
- Account
- Date
- Ticker
- Quantity
- Price
- Exchange Rate
- Net Cash Flow
- Currency
- Name
- Type
- Region
- Sector
- Issuer
- Multiplier

---

## DividendsCoupons

Worksheet dedicated to dividends and coupons.

Supported columns:

- ID
- Date
- Net Dividend
- Gross Dividend
- Name
- Currency

> Note
>
> To correctly link dividends and coupons, the ID column should be defined in the Operations worksheet to ensure a unique relationship.
>
> If the same asset is held across different brokers or accounts, different IDs should be used.

---

## CashMovements

Optional worksheet for cash management.

Supported columns:

- Date
- Currency
- Amount
- Description

Examples:

- Bank Transfer
- Deposit
- Withdrawal
- Internal Transfer
- Transfer Between Accounts

---

## Start

Optional worksheet used to load existing initial positions.

Useful when starting portfolio analysis from a pre-existing situation without importing the entire transaction history.

## Manual Values

Optional worksheet for entering historical valuations of instruments unavailable on Yahoo Finance, such as insurance policies, pension funds, and other investments.

Supported columns:

- Date
- Ticker
- Value
- Currency (optional EUR used as default if not defined )

### Value Interpolation

Between two available valuations, the application uses time-based linear interpolation to reconstruct daily values.

Intermediate values are estimates and do not represent actual market quotations.

After the latest available valuation, the last known value is carried forward.

Interpolation allows the construction of a continuous historical series, but it may affect return, volatility, and risk statistics.

For more representative analyses, users are encouraged to update manual valuations regularly.

---

# Application Features

# Dashboard

The Dashboard provides a consolidated view of the portfolio.

Main metrics include:

- Portfolio Value
- Invested Capital
- Total Profit and Loss
- Profit and Loss Percentage
- TWR
- CAGR
- Cash Position
- Benchmark Comparison

---

# Positions

The Positions section displays all currently open positions.

Available information:

- Current Price
- Local Price
- Quantity
- Market Value
- Average Cost
- Profit and Loss
- Profit and Loss Percentage
- Daily Profit and Loss
- 7-Day Profit and Loss
- 30-Day Profit and Loss

The Local Price column is shown only for assets denominated in currencies other than EUR.

---

# Operations

Displays the complete transaction history.

Available filters:

- Active Positions Only
- Broker
- Account
- Type
- Operation

---

# Multi-Account Support

The application supports multiple accounts within the same broker.

Examples:

- IBKR Trading
- IBKR Investments
- PIR
- ETF Account
- Securities Account

The Account filter is displayed automatically only when at least two different accounts are available.

---

# Dividends

The Dividends section allows monitoring of:

- Net Dividends
- Coupons
- Total Income Received
- Distribution History

Dividends are included in overall portfolio performance calculations.

---

# Benchmark

The portfolio can be compared against one or more benchmarks.

Available metrics:

- Performance
- CAGR
- Volatility
- Maximum Drawdown
- Sharpe Ratio

---

# Historical Analysis

The application automatically calculates:

- Cumulative Performance
- TWR
- CAGR
- Capital Growth
- Annual Returns
- YTD Performance

---

# Advanced Metrics

Several risk and return metrics are available.

## Performance

Total portfolio return.

## CAGR

Compound Annual Growth Rate.

## Volatility

Measure of return variability.

## Maximum Drawdown

Largest loss observed between a portfolio peak and the subsequent trough.

## Sharpe Ratio

Risk-adjusted return indicator.

---

# Best and Worst Periods

The application automatically identifies:

## Best Days

Days with the highest returns.

## Worst Days

Days with the lowest returns.

These statistics can be used to analyze portfolio behavior and seasonality.

---

# Monte Carlo Simulation

Monte Carlo Simulation allows evaluating possible future portfolio scenarios.

Objectives:

- Analyze uncertainty
- Simulate thousands of possible future paths
- Evaluate risk
- Estimate potential future outcomes

Main outputs:

- Bearish Scenario
- Central Scenario
- Bullish Scenario
- Distribution of Outcomes

The simulation is not intended as a forecast, but as a range of statistically possible future outcomes.

---

# Efficient Frontier

The Efficient Frontier generates thousands of possible portfolio allocations.

For each portfolio the following are estimated:

- Expected Return
- Volatility
- Sharpe Ratio

---

## Minimum Volatility Portfolio

Portfolio with the lowest volatility.

---

## Maximum Sharpe Portfolio

Portfolio with the highest risk-adjusted return.

---

## Selected Portfolio

Any point on the Efficient Frontier can be selected for detailed analysis.

Available information:

- Portfolio Allocation
- Historical Comparison
- Comparative Metrics

---

# Historical Frontier Comparison

For the selected portfolio the application provides:

- Historical comparison chart
- Comparison with the current portfolio
- Comparison with benchmarks

Available metrics:

- Performance
- CAGR
- Volatility
- Maximum Drawdown
- Sharpe Ratio

---

# Allocations

The allocation table displays:

- Current Portfolio
- Minimum Volatility Portfolio
- Maximum Sharpe Portfolio
- Selected Portfolio

---

# Portfolio Formula

The application automatically generates formulas compatible with the Portfolio Simulator.

Example:

CSSPX.MI*60 + EIMI.MI*20 + AGGH.MI*20

Available formulas:

- Current Portfolio Formula
- Selected Portfolio Formula

Formulas can be copied and reused directly in portfolio simulations.

---

# Custom Portfolios

Portfolios can be created using text-based formulas.

Examples:

CSSPX.MI*100

CSSPX.MI*60 + EIMI.MI*40

VWCE.DE*70 + AGGH.MI*30

Weights are expressed as percentages.

---

# Notes

- Results depend on the quality and completeness of the available data.
- Some assets may have limited historical data.
- Efficient Frontier and Monte Carlo simulations do not constitute investment recommendations.
- Past performance does not guarantee future results.

---

# Changelog

## Version 2.x

Main additions:

- Multi-account support
- Dynamic account filter
- Local price display for foreign assets
- Historical comparison chart in the Efficient Frontier
- Current portfolio formula
- Selected portfolio formula
- Advanced Efficient Frontier metrics
- Benchmark improvements
- Performance engine enhancements

---

Happy Investing!
