import streamlit as st

def app():
    # Center the title using HTML and CSS
    st.markdown(
        """
        <h1 style='text-align: center;'>STOCK PRICE PREDICTION</h1>
        """,
        unsafe_allow_html=True
    )

    # Center the welcome message
    st.markdown(
        """
        <p style='text-align: center;'>Welcome to the Stock Price Prediction Webpage!</p>
        <p style='text-align: center;'>Use the sidebar to navigate to different sections.</p>
        """,
        unsafe_allow_html=True
    )