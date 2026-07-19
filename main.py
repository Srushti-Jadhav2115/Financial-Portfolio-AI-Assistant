import yfinance as yf
import matplotlib.pyplot as plt 
import mplfinance as mpf
import pickle
import sys
import os
import datetime as dt
import json
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
import numpy as np

# Placeholder for fetching exchange rate (replace with actual implementation)
def fetch_exchange_rate():
    return 75.0  # Assuming 1 USD = 75 INR

# Check if portfolio.pkl exists, if not create an empty portfolio
if os.path.exists('data/portfolio.pkl'):
    with open('data/portfolio.pkl','rb') as f:
        portfolio = pickle.load(f)
else:
    portfolio = {}

def save_portfolio():
    with open('data/portfolio.pkl', 'wb') as f:
        pickle.dump(portfolio, f)
def add_portfolio():
    ticker = input("Which stock do you want to add: ")
    amount = int(input("How many shares do you want to add: "))
    if ticker in portfolio.keys():
        portfolio[ticker] += amount
    else:
        portfolio[ticker] = amount
    save_portfolio()
    print(f"Added {amount} shares of {ticker} to your portfolio.")

def remove_portfolio():
    ticker = input("Which stock do you want to sell: ")
    amount = int(input("How many shares do you want to sell: "))
    if ticker in portfolio.keys():
        if amount <= portfolio[ticker]:
            portfolio[ticker] -= amount
            if portfolio[ticker] == 0:
                del portfolio[ticker]
            save_portfolio()
            print(f"Removed {amount} shares of {ticker} from your portfolio.")
        else:
            print("You don't have enough shares!")
    else:
        print(f"You don't own shares of {ticker}")

def show_portfolio():
    if not portfolio:
        print("Your portfolio is empty.")
    else:
        print("Your portfolio: ")
        for ticker in portfolio.keys():
            print(f"You own {portfolio[ticker]} shares of {ticker}")

def portfolio_worth():
    total_value = 0
    exchange_rate = fetch_exchange_rate()
    for ticker in portfolio.keys():
        try:
            stock = yf.Ticker(ticker)
            if not stock.info or 'error' in stock.info:
                print(f"No data found for ticker symbol {ticker}. It might be invalid or delisted.")
                continue
            # Fetch the last closing price
            price = stock.history(period='1d')['Close'].iloc[-1]
            total_value += price * portfolio[ticker]
        except (IndexError, KeyError) as e:
            print(f"Error fetching data for {ticker}: {e}")
        except Exception as e:
            print(f"An error occurred for {ticker}: {e}")
    total_value_inr = total_value * exchange_rate
    print(f"Your portfolio is worth {total_value_inr:.2f} INR")

def portfolio_gains():
    starting_date = input("Enter a date for comparison (YYYY-MM-DD): ")
    exchange_rate = fetch_exchange_rate()
    sum_now = 0
    sum_then = 0
    try:
        for ticker in portfolio.keys():
            stock = yf.Ticker(ticker)
            data = stock.history(start=starting_date, end=dt.datetime.now().strftime('%Y-%m-%d'))
            price_now = data['Close'].iloc[-1]
            price_then = data.loc[data.index == starting_date]['Close'].values[0]
            sum_now += price_now * portfolio[ticker]
            sum_then += price_then * portfolio[ticker]
        total_gain = sum_now - sum_then
        total_gain_inr = total_gain * exchange_rate
        print(f"Relative Gains: {((sum_now - sum_then) / sum_then) * 100}%")
        print(f"Absolute Gains: {total_gain_inr:.2f} INR")
    except IndexError:
        print("There was no trading on this day")
    except Exception as e:
        print(f"An error occurred: {e}")

def plot_chart():
    ticker = input("Choose a ticker symbol: ")
    starting_string = input("Choose a starting date (DD/MM/YYYY): ")

    plt.style.use('dark_background')

    start = dt.datetime.strptime(starting_string, "%d/%m/%Y")
    end = dt.datetime.now()

    stock = yf.Ticker(ticker)

    # Check if the ticker is valid
    if not stock.info or 'error' in stock.info:
        print(f"No data found for ticker symbol {ticker}. It might be invalid or delisted.")
        return

    data = stock.history(start=start, end=end)

    if data.empty:
        print("No data found for the given ticker symbol or date range.")
        return

    # Ensure the index is a DatetimeIndex
    if not isinstance(data.index, pd.DatetimeIndex):
        data.index = pd.to_datetime(data.index)

    colors = mpf.make_marketcolors(up='#00ff00', down='#ff0000', wick='inherit', edge='inherit', volume='in')
    mpf_style = mpf.make_mpf_style(base_mpf_style='nightclouds', marketcolors=colors)
    mpf.plot(data, type='candle', style=mpf_style, volume=True)

def predict_stock_price():
    def fetch_historical_data(ticker, period='5y'):
        stock = yf.Ticker(ticker)
        data = stock.history(period=period)
        data['Close'] = data['Close'] * fetch_exchange_rate()
        return data

    def prepare_data(data):
        data['Date'] = data.index
        data['Date'] = data['Date'].map(pd.Timestamp.toordinal)
        X = data[['Date']]
        y = data['Close']
        return train_test_split(X, y, test_size=0.2, random_state=42)

    def train_model(X_train, y_train):
        model = LinearRegression()
        model.fit(X_train, y_train)
        return model

    def predict_price(model, date):
        date_ordinal = pd.Timestamp(date).toordinal()
        return model.predict(np.array([[date_ordinal]]))[0]

    ticker = input("Enter the ticker symbol for prediction: ")
    future_date = input("Enter the future date for prediction (YYYY-MM-DD): ")

    data = fetch_historical_data(ticker)
    X_train, X_test, y_train, y_test = prepare_data(data)
    model = train_model(X_train, y_train)

    predicted_price = predict_price(model, future_date)
    print(f"The predicted stock price of {ticker} on {future_date} in INR is {predicted_price:.2f}")

def bye():
    print("GoodBye!")
    sys.exit(0)

def greeting():
    print("Hello! How can I assist you today?")

mappings = {
    'plot_chart': plot_chart,
    'add_portfolio': add_portfolio,
    'remove_portfolio': remove_portfolio,
    'show_portfolio': show_portfolio,
    'portfolio_worth': portfolio_worth,
    'portfolio_gains': portfolio_gains,
    'predict_stock_price': predict_stock_price,
    'bye': bye,
    'greeting': greeting
}

class SimpleAssistant:
    def __init__(self, intents, mappings):
        self.intents = intents
        self.mappings = mappings

    def train_model(self):
        pass

    def save_model(self):
        pass

    def request(self, message):
        for intent in self.intents['intents']:
            for pattern in intent['patterns']:
                if pattern.lower() in message.lower():
                    action = self.mappings.get(intent['tag'], self.default_response)
                    action()
                    return

    def default_response(self):
        print("I'm sorry, I didn't understand that. Can you please rephrase?")

# Load intents
with open('intents.json') as json_file:
    intents = json.load(json_file)

assistant = SimpleAssistant(intents, mappings)
assistant.train_model()
assistant.save_model()

while True:
    message = input("")
    assistant.request(message)

