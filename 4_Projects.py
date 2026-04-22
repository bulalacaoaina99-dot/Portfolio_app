import streamlit as st

st.set_page_config(page_title="Projects", page_icon="📂", layout="wide")

projects_css = """
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to right, #1f4037, #99f2c8);
    color: white;
}
h1 {
    font-family: 'Trebuchet MS', sans-serif;
    color: #ffffff;
    text-align: center;
    font-size: 3em;
}
[data-testid="stExpander"] {
    background-color: #2c3e50;
    color: #ffffff;
    border-radius: 8px;
}
</style>
"""
st.markdown(projects_css, unsafe_allow_html=True)


st.title("📂 My Projects")

projects = {
    "Brand identity package": "logo, Color Palette, Typography, Mockups.",
    "Poster Series ": "Music festival, Social cause, or Fictional event.",
    "Magazine Layout": "Emphasis on typography and visual hierarchy."
}

for name, desc in projects.items():
    with st.expander(name):
        st.write(desc)
