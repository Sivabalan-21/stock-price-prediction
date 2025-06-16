import pandas as pd
import yfinance as yf
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt
import streamlit as st

def app(ticker, start_date, end_date, future_days):
    st.title("ARIMA Stock Price Prediction")

    # Fetch stock data
    stock_data = yf.download(ticker, start=start_date, end=end_date)[['Open', 'Close']]

    # Check if data is empty
    if stock_data.empty:
        st.error(f"No data found for {ticker}. Check the ticker symbol or date range.")
        return

    # Display historical data
    st.subheader("Historical Stock Prices")
    st.write(stock_data)

    # Train ARIMA models
    try:
        close_model = ARIMA(stock_data['Close'], order=(3, 1, 3)).fit()
        open_model = ARIMA(stock_data['Open'], order=(3, 1, 3)).fit()
    except Exception as e:
        st.error(f"Error training ARIMA model: {e}")
        return

    # Forecast future prices
    try:
        forecast_index = pd.date_range(stock_data.index[-1] + pd.Timedelta(days=1), periods=future_days, freq='B')
        close_forecast = pd.Series(close_model.forecast(steps=future_days).values, index=forecast_index)
        open_forecast = pd.Series(open_model.forecast(steps=future_days).values, index=forecast_index)
    except Exception as e:
        st.error(f"Error forecasting prices: {e}")
        return

    # Combine historical and forecasted data
    historical_close = stock_data['Close']
    historical_open = stock_data['Open']

    # Create DataFrames for forecasted data
    forecast_df = pd.DataFrame({
        'Date': forecast_index,
        'Forecasted Open Price': open_forecast,
        'Forecasted Close Price': close_forecast
    })

    # Display forecasted data
    st.subheader("Forecasted Stock Prices")
    st.write(forecast_df)

    # Print historical and forecasted values in the console
    print("Historical Close Prices:")
    print(historical_close)
    print("\nHistorical Open Prices:")
    print(historical_open)
    print("\nForecasted Open Prices:")
    print(open_forecast)
    print("\nForecasted Close Prices:")
    print(close_forecast)

    # Plot results
    plt.figure(figsize=(10, 5))
    plt.plot(stock_data['Close'], label='Historical Close Prices', color='blue')
    plt.plot(stock_data['Open'], label='Historical Open Prices', color='green')
    plt.plot(close_forecast, label='Forecast Close Prices', linestyle='dashed', color='red')
    plt.plot(open_forecast, label='Forecast Open Prices', linestyle='dashed', color='orange')
    plt.xlabel('Date')
    plt.ylabel('Price')
    plt.title(f'Forecasted Open & Close Prices for {ticker}')
    plt.legend()
    st.pyplot(plt)