import streamlit as st
import hashlib
import sqlite3
import os

DATABASE_FILE = "user_data.db"

def create_database():
    """Creates the database and user table if they don't exist."""
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            email TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

def hash_password(password):
    """Hashes a password for secure storage."""
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(entered_password, stored_password):
    """Verifies a password against its stored hash."""
    return hash_password(entered_password) == stored_password

def create_profile_layout():
    st.title("Create Your Profile")

    with st.form("profile_form"):
        username = st.text_input("Username", help="Choose a unique username.")
        email = st.text_input("Email", help="Enter your email address.")
        password = st.text_input("Password", type="password", help="Enter a strong password.")
        confirm_password = st.text_input("Confirm Password", type="password", help="Confirm your password.")

        submit_button = st.form_submit_button("Create Account")

        if submit_button:
            if not username or not email or not password or not confirm_password:
                st.error("Please fill in all required fields.")
            elif password != confirm_password:
                st.error("Passwords do not match.")
            elif len(password) < 8:
                st.error("Password must be at least 8 characters long.")
            else:
                hashed_password = hash_password(password)

                try:
                    conn = sqlite3.connect(DATABASE_FILE)
                    cursor = conn.cursor()
                    cursor.execute(
                        "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                        (username, email, hashed_password),
                    )
                    conn.commit()
                    conn.close()
                    st.success("Account created successfully!")
                    st.session_state.account_created = True
                except sqlite3.IntegrityError:
                    st.error("Username already exists. Please choose a different username.")

    if st.session_state.get("account_created", False):
        if st.button("Login"):
            st.session_state.page = "login"
            st.session_state.account_created = False
            st.rerun()

def login_layout():
    st.title("Already an User?")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit_button = st.form_submit_button("Login")

        if submit_button:
            try:
                conn = sqlite3.connect(DATABASE_FILE)
                cursor = conn.cursor()
                cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
                result = cursor.fetchone()
                conn.close()

                if result and verify_password(password, result[0]):
                    st.success("Login successful!")
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.session_state.page = "home"
                    st.rerun()
                else:
                    st.error("Invalid username or password.")
            except sqlite3.Error as e:
                st.error(f"Database error: {e}")

def main():
    if not os.path.exists(DATABASE_FILE):
        create_database()

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "page" not in st.session_state:
        st.session_state.page = "login"

    if st.session_state.page == "login":
        login_layout()
        st.write("New User?")
        if st.button("Create Account"):
            st.session_state.page = "create_account"

    elif st.session_state.page == "create_account":
        create_profile_layout()

    elif st.session_state.page == "profile" and not st.session_state.logged_in:
        st.session_state.page = "Login"
        st.rerun()