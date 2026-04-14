import streamlit as st
from footer import footer


if st.session_state.get("logged_in") == None:
    st.session_state["logged_in"] = False


def login():
    st.session_state.logged_in = True


def logout():
    st.session_state.logged_in = False

st.set_page_config(page_title="Report")

st.markdown("# Report")
with st.sidebar:# avoid having to just repeatedly call st.sidebar
    st.header("Report")

    if st.session_state.logged_in:
        st.success("Logged in")
        st.button("Log out", key="logout", on_click=logout)
    else:
        st.warning("Not logged in")
        st.button("Log in", key="login", on_click=login)

    st.write("This site is copyright Fake Company LLC Inc., 2024")

st.write(
    """
        Here is a page with a report on it.
    """
)

st.bar_chart({"data": [1, 5, 2, 6, 2, 1]})

st.write(
    """
    Look at those numbers. Amazing.
"""
)

with st.expander("Company Info"):
    st.write(
        """
        Fake Company LLC Inc. is located at 1600 Amphitheatre Parkway Mountain View, CA 94043
    """
    )

with st.expander("Links"):
    st.markdown(
        """
        [Google](https://google.com)

        [Gemini](https://gemini.google.com)

        [Streamlit Docs](https://docs.streamlit.io/)
    """
    )

