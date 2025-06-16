import yfinance as yf
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential # type: ignore
from tensorflow.keras.layers import LSTM, Dense, Dropout # type: ignore
from sklearn.preprocessing import MinMaxScaler
import matplotlib.pyplot as plt
import datetime
import streamlit as st
import pandas as pd

def create_lstm_model(ticker, start_date, end_date, lookback=60, epochs=50, batch_size=32):
    try:
        # Download stock data
        data = yf.download(ticker, start=start_date, end=end_date)
        if data.empty:
            st.error(f"No data found for {ticker}. Check the ticker symbol or date range.")
            return None, None, None, None, None, None

        # Extract closing prices and scale them
        prices = data['Close'].values.reshape(-1, 1)
        scaler = MinMaxScaler(feature_range=(0, 1))
        scaled_prices = scaler.fit_transform(prices)

        # Prepare data for LSTM model
        X, y = [], []
        for i in range(lookback, len(scaled_prices)):
            X.append(scaled_prices[i - lookback:i, 0])
            y.append(scaled_prices[i, 0])
        X, y = np.array(X), np.array(y)

        # Reshape X for LSTM input
        X = np.reshape(X, (X.shape[0], X.shape[1], 1))

        # Build LSTM model
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=(X.shape[1], 1)),
            Dropout(0.2),
            LSTM(50, return_sequences=True),
            Dropout(0.2),
            LSTM(50),
            Dropout(0.2),
            Dense(1)
        ])
        model.compile(optimizer='adam', loss='mean_squared_error')

        # Train the model
        model.fit(X, y, epochs=epochs, batch_size=batch_size, verbose=1)

        return model, scaler, data, prices, scaled_prices, lookback
    
    except Exception as e:
        st.error(f"Error: {e}")
        return None, None, None, None, None, None

def predict_full_range(model, scaler, scaled_prices, lookback):
    predicted_prices = []
    input_data = scaled_prices[:lookback].reshape(1, -1, 1)  # First 60 days as input

    for _ in range(len(scaled_prices) - lookback):
        predicted_scaled = model.predict(input_data)
        predicted_price = scaler.inverse_transform(predicted_scaled.reshape(-1, 1))[0][0]
        predicted_prices.append(predicted_price)

        # Update input_data to slide forward
        input_data = np.append(input_data[:, 1:, :], predicted_scaled.reshape(1, 1, 1), axis=1)

    return predicted_prices

def predict_future_prices(model, scaler, recent_data, future_days=150):
    future_predictions = []
    input_data = recent_data[-60:].reshape(1, -1, 1)  # Use last 60 days as input

    for _ in range(future_days):
        predicted_scaled = model.predict(input_data)
        predicted_price = scaler.inverse_transform(predicted_scaled.reshape(-1, 1))[0][0]
        future_predictions.append(predicted_price)

        # Update input data with the new prediction
        input_data = np.append(input_data[:, 1:, :], predicted_scaled.reshape(1, 1, 1), axis=1)

    return future_predictions

def app(ticker, start_date, end_date, future_days):
    st.title("LSTM Stock Price Prediction")

    # Train the LSTM model
    model, scaler, data, actual_prices, scaled_prices, lookback = create_lstm_model(ticker, start_date, end_date)

    if model is not None and scaler is not None and data is not None:
        # Predict prices from start_date to end_date
        predicted_prices = predict_full_range(model, scaler, scaled_prices, lookback)
        
        # Predict future stock prices (after end_date)
        recent_prices = scaler.transform(data['Close'].values.reshape(-1, 1))
        future_prices = predict_future_prices(model, scaler, recent_prices, future_days)

        # Ensure data is not empty before accessing index
        if not data.empty:
            last_date = data.index[-1]  # Last known actual data date
            future_dates = [last_date + datetime.timedelta(days=i) for i in range(1, future_days + 1)]

            # Combine historical and predicted prices into a DataFrame
            historical_df = pd.DataFrame({
                'Date': data.index[lookback:],
                'Actual Prices': actual_prices.flatten()[lookback:],
                'Predicted Prices': predicted_prices
            })

            # Combine future predictions into a DataFrame
            forecast_df = pd.DataFrame({
                'Date': future_dates,
                'Future Predictions': future_prices
            })

            # Display historical and predicted prices
            st.subheader("Historical and Predicted Prices")
            st.write(historical_df)

            # Display future predictions
            st.subheader("Future Predictions")
            st.write(forecast_df)

            # Print historical and forecasted values in the console
            print("Historical and Predicted Prices:")
            print(historical_df)
            print("\nFuture Predictions:")
            print(forecast_df)

            # Plot actual, predicted, and future prices
            plt.figure(figsize=(12, 6))
            plt.plot(data.index, actual_prices, label="Actual Prices", color='blue')
            plt.plot(data.index[lookback:], predicted_prices, linestyle='-', label="Predicted Prices", color='red')
            plt.plot(future_dates, future_prices, linestyle='-', label="Future Predictions", color='green')
            plt.title(f"{ticker} Stock Price Prediction")
            plt.xlabel("Date")
            plt.ylabel("Price")
            plt.xticks(rotation=45)
            plt.legend()
            st.pyplot(plt)
        else:
            st.warning("No data available to generate predictions.")
    else:
        st.error("Model training failed.")