import streamlit as st

st.set_page_config(page_title="About")

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False


def login():
    st.session_state.logged_in = True


def logout():
    st.session_state.logged_in = False


st.markdown("# About")
with st.sidebar:# avoid having to just repeatedly call st.sidebar
    st.header("About")

    if st.session_state.logged_in:
        st.success("Logged in")
        st.button("Log out", key="logout", on_click=logout)
    else:
        st.warning("Not logged in")
        st.button("Log in", key="login", on_click=login)

    st.write("This site is copyright Fake Company LLC Inc., 2024")

st.markdown(
    """
    Fake Company LLC Inc. is a fake company created in 2024 for the purposes of making a website with a lot of redundant code.

    It produces nothing and has $0 a year in revenue.

    Usually, companies are not called both "LLC" and "Inc." and must choose one, but this is a fake company so it has both just to be funny.

    Here is a logo that I created with Gemini. It has too many "L"s.
    """
)

st.image("./assets/fake_company.png")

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
