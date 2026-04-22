import streamlit as st

st.set_page_config(page_title="Skills", page_icon="🛠️", layout="wide")


skills_css = """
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
h2 {
    color: #f0f0f0;
    font-family: 'Verdana', sans-serif;
    margin-top: 25px;
}
[data-testid="stMarkdownContainer"] {
    font-size: 1.1em;
}
</style>
"""
st.markdown(skills_css, unsafe_allow_html=True)

st.title("🛠️ Skills")

st.subheader("Programming")
st.progress(60)
st.write("Python")
st.progress(50)
st.write("JavaScript")
st.progress(75)
st.write("PHP")

st.subheader("Design")
st.progress(95)
st.write("Canva / UI Design")

st.subheader("Tools")
st.write("- GitHub")
st.write("- VS Code")
st.write("- Streamlit")
