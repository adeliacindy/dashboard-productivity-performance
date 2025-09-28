import streamlit as st
from components.login import login
from components.dashboard import dashboard

def main():
    st.set_page_config(
        page_title="Dashboard Productivity Performance",
        layout="wide"  # Enable fullscreen layout
    )

    if "page" not in st.session_state:
        st.session_state["page"] = "/login"

    if st.session_state["page"] == "/login":
        if "authenticated" in st.session_state and st.session_state["authenticated"]:
            st.session_state["page"] = "/dashboard"
        else:
            login()
    elif st.session_state["page"] == "/dashboard":
        if "authenticated" in st.session_state and st.session_state["authenticated"]:
            dashboard()
        else:
            st.session_state["page"] = "/login"
            st.warning("Please log in to access the dashboard.")
            login()

if __name__ == "__main__":
    main()