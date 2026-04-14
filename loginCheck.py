import streamlit as st

def initialize_session():
    """Sets up the initial state for the app."""
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

def login():
    st.session_state.logged_in = True

def logout():
    st.session_state.logged_in = False

def render_sidebar(page_title):
    with st.sidebar:# avoid having to just repeatedly call st.sidebar
        st.header(page_title)

        if st.session_state.logged_in:
            st.success("Logged in")
            st.button("Log out", key="logout", on_click=logout)
        else:
            st.warning("Not logged in")
            st.button("Log in", key="login", on_click=login)

        st.text("This site is copyright Fake Company LLC Inc., 2024")