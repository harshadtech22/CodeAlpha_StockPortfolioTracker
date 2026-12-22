# 📈 Stock Portfolio Tracker

A Python-based Stock Portfolio Tracker that fetches the latest available stock prices using the **Twelve Data API**, calculates investment values and saves portfolio details in a CSV file.

This project was developed as part of the **CodeAlpha Python Programming Internship**.

## 🚀 Features

- Fetch latest available stock prices using the Twelve Data API.
- Supports Apple (AAPL), Tesla (TSLA) and Google (GOOG).
- Accept stock symbols from users.
- Enter the number of shares.
- Automatically calculate individual stock investment values.
- Calculate total portfolio investment.
- Save portfolio details in a CSV file.
- Handle invalid stock symbols and API errors.
- Simple and user-friendly command-line interface.

## 🛠️ Technologies Used

- **Python 3** – Main programming language.
- **Requests** – Fetch stock prices from the API.
- **CSV** – Store portfolio information.
- **OS** – Handle file operations.
- **Datetime** – Record date and time.

## 📂 Project Structure

```text
CodeAlpha_StockPortfolioTracker/
│
├── stock_tracker.py       # Main Python application
├── portfolio.csv          # Saved portfolio information
├── requirements.txt       # Required Python libraries
├── README.md              # Project documentation
└── .gitignore             # Ignored files
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/harshadtech22/CodeAlpha_StockPortfolioTracker.git
```

### 2. Navigate to Project Folder

```bash
cd CodeAlpha_StockPortfolioTracker
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Get Your API Key

This project uses the Twelve Data API.

1. Visit https://twelvedata.com/
2. Create a free account.
3. Open your API dashboard.
4. Generate and copy your API key.

### 5. Configure API Key

Set your API key as an environment variable.

**Windows PowerShell:**

```powershell
$env:TWELVE_DATA_API_KEY="YOUR_API_KEY"
```

**Note:** Never upload your personal API key to GitHub.

### 6. Run the Application

```bash
python stock_tracker.py
```

## 💻 Sample Output

```text
=============================================
       STOCK PORTFOLIO TRACKER
=============================================

Available Stocks:
AAPL - Apple
TSLA - Tesla
GOOG - Google

Enter Stock Symbol (or EXIT): AAPL

Current Price of AAPL: $259.45

Enter Share Quantity: 5

Stock Added Successfully!
Investment: $1297.25

Add another stock? (yes/no): yes

Enter Stock Symbol (or EXIT): TSLA

Current Price of TSLA: $482.30

Enter Share Quantity: 2

Stock Added Successfully!
Investment: $964.60

Add another stock? (yes/no): no

=============================================
             PORTFOLIO SUMMARY
=============================================

AAPL | Quantity: 5 | Price: $259.45 | Investment: $1297.25

TSLA | Quantity: 2 | Price: $482.30 | Investment: $964.60

---------------------------------------------
TOTAL INVESTMENT: $2261.85

Portfolio saved successfully!
```

*Note: Sample prices are illustrative and not actual market quotes.*

## 📊 Investment Calculation

The application calculates individual stock investment using:

**Investment = Stock Price × Quantity**

Total Portfolio Investment:

**Total Investment = Sum of All Stock Investments**

## 📁 CSV Data Storage

The application automatically saves portfolio details in `portfolio.csv`.

| Date | Stock | Quantity | Price | Investment |
|---|---|---:|---:|---:|
| Example | AAPL | 5 | 259.45 | 1297.25 |
| Example | TSLA | 2 | 482.30 | 964.60 |

## 📚 Python Concepts Used

- Variables and Data Types
- Dictionaries and Lists
- Functions
- Loops and Conditional Statements
- Exception Handling
- API Integration
- File Handling
- CSV Module
- External Python Libraries

## 🔐 Security

- API keys are stored using environment variables.
- Personal API credentials should never be committed to GitHub.
- The `.gitignore` file helps prevent accidental uploads of sensitive files.

## 🎯 Project Objective

The main objective of this project is to develop practical Python programming skills by integrating an external stock market API, performing investment calculations and managing data using CSV file handling.

## 👨‍💻 Author

**Harshad Prasad**

Python Programming Intern at CodeAlpha

GitHub: https://github.com/harshadtech22

## 🏢 Internship

**CodeAlpha – Python Programming Internship**

## 📄 License

This project is created for educational and internship purposes.
