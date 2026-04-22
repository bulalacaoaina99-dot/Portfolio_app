import streamlit as st

st.set_page_config(page_title="My Portfolio", page_icon="💼", layout="wide")


app_css = """
<style>
/* Background gradient */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #1f4037, #99f2c8);
    color: white;
}

/* Title styling */
h1 {
    font-family: 'Trebuchet MS', sans-serif;
    color: #ffffff;
    text-align: center;
    font-size: 3em;
    margin-top: 20px;
}

/* Subheader styling */
h2, h3 {
    color: #f0f0f0;
    font-family: 'Verdana', sans-serif;
}

/* Success box styling */
[data-testid="stSuccess"] {
    background-color: #2c3e50;
    color: #ffffff;
    border-radius: 8px;
    padding: 10px;
    font-size: 1.1em;
    text-align: center;
}
</style>
"""
st.markdown(app_css, unsafe_allow_html=True)

st.title("💼 Welcome to My Portfolio")
st.write("""
Navigate through my portfolio using the sidebar.

Sections included:
- Home
- About Me
- Skills
- Projects
- Contact
""")

st.success("✨ Simple Portfolio Multipage App using Streamlit")
