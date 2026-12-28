# Financial Portfolio AI Assistant

An AI-powered financial portfolio management and stock analysis application developed using Python and machine learning. The application enables users to manage their stock investments, monitor portfolio performance, analyze historical market trends, and explore potential future stock price movements through machine learning-based predictions.

## Overview

The Financial Portfolio AI Assistant brings portfolio tracking, stock market analysis, data visualization, and AI-assisted insights together in a single application.

It uses historical stock market data obtained through Yahoo Finance to analyze stock performance and provide useful information about portfolio value, investment gains, and market trends. Machine learning techniques are also incorporated to generate stock price predictions based on historical data.

The project aims to simplify stock portfolio monitoring and make financial data easier to understand through interactive visualizations and an AI-based assistant.

## Key Features

- **Portfolio Management:** Add and manage stock holdings to maintain an organized record of investments.
- **Stock Price Prediction:** Apply machine learning models to historical stock data to estimate potential future stock prices.
- **Portfolio Worth Calculation:** Calculate the overall value of the stock portfolio based on available market prices.
- **Portfolio Gain Analysis:** Analyze investment gains and losses to understand portfolio performance.
- **Candlestick Chart Visualization:** Visualize stock price movements, including opening, closing, high, and low prices.
- **AI-Based Assistant:** Provide an assistant interface to help users explore portfolio-related information and stock market analysis.
- **Historical Stock Data:** Retrieve historical stock market information using the Yahoo Finance API through `yfinance`.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| yfinance | Retrieving historical stock market data |
| Pandas | Data processing and manipulation |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| mplfinance | Candlestick chart generation |
| Scikit-learn | Machine learning and stock price prediction |
| Pickle | Saving and loading trained machine learning models |
| JSON | Storing and managing structured data |

## Application Workflow

1. **Stock Data Retrieval:** Historical stock market data is collected using Yahoo Finance.
2. **Data Processing:** Pandas and NumPy are used to organize and process the collected financial data.
3. **Portfolio Analysis:** Stock holdings are evaluated to calculate portfolio worth and investment gains.
4. **Machine Learning:** Historical stock data is used by machine learning models to generate price predictions.
5. **Data Visualization:** Stock trends and price movements are presented through charts, including candlestick visualizations.
6. **AI Assistance:** The assistant provides an interface for accessing portfolio-related information and analysis.

## Installation and Setup

### Prerequisites
- Python 3.x
- pip package manager

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <project-folder>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python main.py
```

## Project Structure

```text
Financial-Portfolio-AI-Assistant/
│
├── main.py
├── requirements.txt
├── models/
├── data/
└── other application files
```

*Note: The project structure above is illustrative. Update it according to the actual repository files.*

## Future Enhancements

- Integration with real-time stock market data.
- Support for additional stock exchanges and financial instruments.
- Advanced portfolio diversification and risk analysis.
- Improved prediction models using additional market indicators.
- Historical portfolio performance reports and downloadable summaries.
- Personalized investment insights based on portfolio performance.

## Disclaimer

This application is developed for educational and analytical purposes. Stock price predictions are estimates based on historical data and machine learning models. They do not guarantee future market performance and should not be considered financial advice.

## Project Maintainer

**Srushti Jadhav**
