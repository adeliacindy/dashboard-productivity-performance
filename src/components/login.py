import streamlit as st
import yaml

def load_users():
    with open("src/users.yaml", "r") as file:
        data = yaml.safe_load(file)
        return data["users"]

def login():
    users = load_users()
    if "authenticated" not in st.session_state or not st.session_state["authenticated"]:
        st.title("Login")
        st.write("Please enter your credentials below:")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            if username in users and users[username] == password:
                st.session_state["authenticated"] = True
                st.session_state["username"] = username
                st.session_state["page"] = "/dashboard"  # Update page state
                st.rerun()  # Trigger immediate rerun to reflect state changes
            else:
                st.error("Invalid username or password")