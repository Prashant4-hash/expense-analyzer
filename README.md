# Personal Expense & Budget Analyzer

A lightweight, zero-dependency Python CLI tool for analyzing personal spending from CSV transaction files using only the Python standard library.

## Features
- **Summary metrics:** Calculates total transactions, overall spend, and average spend per transaction.
- **Category breakdown:** Groups expenses by category with percentage shares and ASCII bar charts.
- **Monthly trends:** Tracks total spending per month to spot shifts over time.
- **Outlier detection:** Flags notable spending spikes (`> 1.5x` your average transaction).

## Requirements
- Python 3.10+
- No external libraries required (`csv`, `collections`, `datetime`, and `io` only)

## Project Structure
```text
expense-analyzer/
├── expense_analyzer.py
├── expenses.csv          # Optional: your own data
└── README.md
