# Financial Portfolio AI Assistant

A Python-based stock portfolio management and analysis application that integrates historical market data, portfolio valuation, financial visualization, and machine learning-based stock price prediction through a command-line assistant.

## Overview

The Financial Portfolio AI Assistant is designed to simplify stock portfolio management and provide insights into stock market performance.

The application uses Yahoo Finance to retrieve historical stock data and provides functionality for managing stock holdings, calculating portfolio value, analyzing investment gains, and visualizing stock price movements through candlestick charts.

It also incorporates a Linear Regression model to estimate future stock prices based on historical closing prices. A pattern-based assistant processes user commands and connects them to the corresponding portfolio management and analysis functions.

## Features

### 1. Portfolio Management
- Add stock holdings by specifying ticker symbols and share quantities.
- Remove shares from existing holdings.
- View the stocks and quantities maintained in the portfolio.
- Store portfolio information locally using Pickle serialization.

### 2. Portfolio Valuation
- Calculate the total value of stock holdings using available market prices.
- Convert the calculated portfolio value into INR using the configured exchange rate.
- Handle unavailable or invalid stock data.

### 3. Portfolio Gain Analysis
- Compare stock values between a user-selected historical date and the latest available market data.
- Calculate relative gains as a percentage.
- Calculate absolute portfolio gains in INR.

### 4. Stock Market Visualization
- Retrieve historical stock price information using Yahoo Finance.
- Generate candlestick charts to visualize price movements.
- Display opening, closing, high, low, and volume information.

### 5. Machine Learning-Based Stock Prediction
- Retrieve historical stock data for a selected ticker.
- Prepare date and closing-price data for model training.
- Train a Linear Regression model using Scikit-learn.
- Estimate stock prices for user-specified future dates.

### 6. Command-Line Assistant
- Process user messages through predefined patterns and intents.
- Identify supported commands and execute corresponding application functions.
- Support portfolio operations, stock analysis, predictions, greetings, and exit commands.
- Use `intents.json` to define supported conversational patterns.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| yfinance | Historical stock market data retrieval |
| Pandas | Financial data processing and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Chart visualization |
| mplfinance | Candlestick chart generation |
| Scikit-learn | Linear Regression and machine learning |
| Pickle | Local portfolio storage and model serialization |
| JSON | Assistant intent configuration |

## Application Workflow

1. **User Interaction:** The user enters commands through the command-line interface.
2. **Intent Recognition:** The assistant compares the entered message against predefined patterns in `intents.json`.
3. **Function Execution:** The identified intent is mapped to the corresponding application function.
4. **Market Data Retrieval:** Yahoo Finance provides historical and available stock market information.
5. **Portfolio Analysis:** The application calculates portfolio valuation and compares stock values across selected dates.
6. **Predictive Modeling:** Historical dates and closing prices are used to train a Linear Regression model and generate price estimates.
7. **Visualization:** Stock price information is presented through candlestick charts.

## Project Structure

```text
Financial-Portfolio-AI-Assistant/
│
├── main.py
├── intents.json
├── requirements.txt
│
└── data/
    └── portfolio.pkl
```

*Update this structure to match the actual repository files. The `portfolio.pkl` file is generated when portfolio data is saved.*

## Installation and Setup

### Prerequisites
- Python 3.x
- pip package manager
- Internet connection for retrieving market data

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python main.py
```

## Supported Assistant Operations

The assistant supports the following operations through predefined conversational patterns:

| Operation | Description |
|---|---|
| Add Portfolio | Add shares of a stock |
| Remove Portfolio | Remove shares from holdings |
| Show Portfolio | Display current holdings |
| Portfolio Worth | Calculate total portfolio value |
| Portfolio Gains | Analyze gains over a selected period |
| Plot Chart | Generate a stock candlestick chart |
| Predict Stock Price | Estimate a future stock price |
| Greeting | Respond to greeting patterns |
| Exit | Terminate the application |

## Future Enhancements

- Integration with live currency exchange rates.
- Support for additional stock exchanges and financial instruments.
- Transaction-level portfolio tracking, including purchase prices and selling history.
- Advanced portfolio performance and risk analysis.
- Improved prediction models using additional financial indicators and historical market features.
- Enhanced natural language processing for more flexible assistant interactions.
- Portfolio performance reports and historical comparisons.

## Disclaimer

Stock price predictions are estimates generated using historical data and machine learning techniques. They do not guarantee future market performance. The application is intended for financial data analysis and informational purposes and should not be considered a substitute for independent financial research or professional investment advice.

## Project Maintainer

**Srushti Jadhav**
