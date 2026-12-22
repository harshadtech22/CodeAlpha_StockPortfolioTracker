# Stock Portfolio Tracker

## Project Structure

```text
CodeAlpha_StockPortfolioTracker/
│
├── stock_tracker.py       # Main Python application
├── portfolio.csv          # Saved portfolio data
├── requirements.txt       # Required Python libraries
├── README.md              # Project documentation
└── .gitignore             # Ignored files
```


## About the Project
A Python-based Stock Portfolio Tracker that fetches the latest available stock prices using the Twelve Data API and calculates total investment.

## Features
- Fetch stock prices using an API.
- Supports AAPL, TSLA and GOOG.
- Accepts stock symbols and share quantities.
- Calculates individual investment values.
- Calculates total portfolio investment.
- Saves portfolio details in CSV format.

## Technologies Used
- Python
- Requests
- CSV
- Twelve Data API

## Installation

Install the required dependency:

```bash
pip install -r requirements.txt
```

## API Configuration

Set your Twelve Data API key as an environment variable.

## Run the Project

```bash
python stock_tracker.py
```

## Developed For
CodeAlpha Python Programming Internship

## Author
Harshad Prasad
