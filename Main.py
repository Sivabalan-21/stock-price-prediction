import streamlit as st
import yfinance as yf
from streamlit_option_menu import option_menu  
import Home
import Login
import LSTM
import ARIMA

# Custom CSS to set a background image
def set_background_image(image_url):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("{image_url}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Add a semi-transparent overlay to improve readability
def add_overlay():
    st.markdown(
        """
        <style>
        .stApp::before {{
            content: "";
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background-color: rgba(255, 255, 255, 0.7); /* Adjust opacity here */
            z-index: -1;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Set the background image (stock market-themed)
background_image_url = "https://as1.ftcdn.net/v2/jpg/03/54/00/74/1000_F_354007466_mm4QilA3n92YWPseqs82gbWxbb06R1i4.jpg"  # Replace with the direct image URL
set_background_image(background_image_url)
add_overlay()

# Predefined list of popular tickers for suggestions
popular_tickers = [
    "AAPL", "MSFT", "GOOGL", "AMZN", "TSLA",  # US stocks
    "TCS.NS", "INFY.NS", "RELIANCE.NS",       # Indian stocks
    "005930.KS", "000660.KS",                 # Korean stocks
    "7203.T", "9984.T",                       # Japanese stocks
    "HSBA.L", "VOD.L",                        # UK stocks
]

def search_tickers(query):
    """Search for tickers based on user input."""
    try:
        # Use yfinance to fetch ticker info
        ticker_info = yf.Ticker(query)
        if ticker_info.info:
            return {
                "ticker": query,
                "name": ticker_info.info.get("longName", "N/A"),
                "sector": ticker_info.info.get("sector", "N/A"),
                "industry": ticker_info.info.get("industry", "N/A"),
            }
        else:
            return None  # Return None if ticker is invalid
    except Exception as e:
        st.error(f"Error fetching ticker: {e}")
        return None

class MultiApp:
    def __init__(self):
        self.apps = []

    def add_app(self, title, function):
        self.apps.append({"title": title, "function": function})

    def run(self):
        # Initialize session state variables
        if "logged_in" not in st.session_state:
            st.session_state.logged_in = False
        if "username" not in st.session_state:
            st.session_state.username = None
        if "page" not in st.session_state:
            st.session_state.page = "login"

        # Sidebar navigation
        with st.sidebar:
            options = ['Home', 'Account']
            if st.session_state.logged_in:
                options.append('Stock Prediction')

            app = option_menu(
                menu_title='Welcome',
                options=options,
                icons=['house-fill', 'person-circle', 'clipboard-data'],
                default_index=0,
            )

            # Logout button
            if st.session_state.get('logged_in', False):
                if st.button("Logout"):
                    st.session_state.logged_in = False
                    st.session_state.username = None
                    st.session_state.page = "login"
                    st.rerun()

        # Navigation logic
        if app == 'Home':
            Home.app()

        if app == 'Account':
            if st.session_state.logged_in:
                st.success(f"You are logged in as {st.session_state.username}!")
                st.info("You can now access the stock price prediction page")
            else:
                Login.main()

        if app == 'Stock Prediction' and st.session_state.logged_in:
            st.title("Stock Price Prediction")

            # Ticker selection
            ticker_query = st.text_input("Search for a stock ticker (e.g., AAPL, TCS.NS):", "AAPL")
            selected_ticker = st.selectbox("Or select a popular ticker:", popular_tickers)
            if not ticker_query:
                ticker_query = selected_ticker
            ticker_info = search_tickers(ticker_query)

            if ticker_info:
                st.success(f"Ticker found: **{ticker_info['ticker']}**")
                st.write(f"**Company Name:** {ticker_info['name']}")
                st.write(f"**Sector:** {ticker_info['sector']}")
                st.write(f"**Industry:** {ticker_info['industry']}")

                # Model selection
                st.markdown("### **ARIMA- AutoRegressive Integrated Moving Average.**", unsafe_allow_html=True)
                st.markdown("### **LSTM- Long Short-Term Memory.**", unsafe_allow_html=True)

                model_option = st.radio("Select Model:", ("ARIMA", "LSTM"))

                # Date and future days input
                start_date = st.text_input("Enter Start Date (YYYY-MM-DD):", "2024-09-01")
                end_date = st.text_input("Enter End Date (YYYY-MM-DD):", "2025-06-01")
                future_days = st.number_input("Enter Number of Future Days to Predict:", min_value=0, max_value=400,step=1)
                if st.button("Predict"):
                    if model_option == "ARIMA":
                        ARIMA.app(ticker_info['ticker'], start_date, end_date, future_days)
                    elif model_option == "LSTM":
                        LSTM.app(ticker_info['ticker'], start_date, end_date, future_days)
            else:
                st.warning("No tickers found. Please enter a valid ticker symbol.")

# Run the MultiApp
if __name__ == "__main__":
    multi_app = MultiApp()
    multi_app.run()