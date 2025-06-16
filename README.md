# Stock Price Prediction Web App

A Streamlit-based web application for predicting stock prices using ARIMA and LSTM models. The app allows users to create accounts, log in securely, and forecast stock prices for a variety of global tickers with interactive visualizations.

## Features

- **User Authentication:**  
  - Secure account creation and login with password hashing (SHA-256) and SQLite database.
- **Stock Data Fetching:**  
  - Download historical stock data from Yahoo Finance.
  - Support for global tickers (US, India, Korea, Japan, UK, etc.).
- **Model Choices:**  
  - **ARIMA:** Time series forecasting using AutoRegressive Integrated Moving Average.
  - **LSTM:** Deep learning model for sequential data using Long Short-Term Memory networks.
- **Interactive UI:**  
  - Clean and modern Streamlit interface.
  - Sidebar navigation for Home, Account, and Stock Prediction.
  - Customizable prediction parameters (date range, future days).
  - Plots and tables showing historical, predicted, and forecasted prices.
- **Background Styling:**  
  - Themed background image and overlay for better readability.

## Demo

![Demo Screenshot](https://as1.ftcdn.net/v2/jpg/03/54/00/74/1000_F_354007466_mm4QilA3n92YWPseqs82gbWxbb06R1i4.jpg)

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Sivabalan-21/stock-price-prediction.git
   cd stock-price-prediction
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   If `requirements.txt` is not available, install manually:
   ```bash
   pip install streamlit yfinance pandas numpy scikit-learn matplotlib tensorflow statsmodels streamlit-option-menu
   ```

3. **Run the application:**
   ```bash
   streamlit run Main.py
   ```

4. **Access the app:**  
   Open the provided local URL in your browser (usually `http://localhost:8501`).

## Usage

1. **Create an Account:**  
   New users can create an account with a unique username, email, and strong password.

2. **Login:**  
   Existing users can log in with their credentials.

3. **Navigate:**  
   Use the sidebar to navigate between Home, Account, and Stock Prediction.

4. **Stock Prediction:**  
   - Search for a ticker or select from popular tickers.
   - Choose the model (ARIMA or LSTM).
   - Set the date range and the number of future days to predict.
   - Click "Predict" to see results with plots and tables.

## File Structure

```
├── ARIMA.py               # ARIMA model and Streamlit UI
├── Home.py                # Home page UI
├── LSTM.py                # LSTM model and Streamlit UI
├── Login.py               # Authentication (Sign Up & Login)
├── Main.py                # Main Streamlit app, navigation, and UI
├── user_data.db           # SQLite database (auto-created)
├── requirements.txt       # Python dependencies (recommended)
```

## Security

- Passwords are stored as SHA-256 hashes.
- User data is stored in a local SQLite database (`user_data.db`).
- Do **not** share the database file if using real credentials.

## Notes

- The app fetches live data from Yahoo Finance, so an internet connection is required.
- LSTM model training may take a while depending on hardware and date range.

## Credits

- [Streamlit](https://streamlit.io/)
- [Yahoo Finance (yfinance)](https://github.com/ranaroussi/yfinance)
- [Statsmodels](https://www.statsmodels.org/)
- [TensorFlow/Keras](https://www.tensorflow.org/)

## License

This project is for educational purposes.
