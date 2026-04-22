import streamlit as st

st.set_page_config(page_title="About", page_icon="🧑‍💻", layout="wide")


about_css = """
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
h2 {
    color: #f0f0f0;
    font-family: 'Verdana', sans-serif;
    margin-top: 25px;
}

/* Paragraph text */
[data-testid="stMarkdownContainer"] {
    font-size: 1.1em;
    line-height: 1.6;
}

/* Info box styling */
[data-testid="stInfo"] {
    background-color: #2c3e50;
    color: #ffffff;
    border-radius: 8px;
    padding: 12px;
    font-size: 1.05em;
}
</style>
"""
st.markdown(about_css, unsafe_allow_html=True)


st.title("🧑‍💻 About Me")

st.markdown("""
I am a Computer Science student who enjoys creating new ideas and and converting it into something incredible.  
I love solving problems and building user-friendly designs.
""")

st.subheader("🎓 Education")
st.write("- BS Computer Science")
st.write("- Trainings in Web Development & Design")

st.subheader("🎯 Goals")
st.write("- Become a Lead Graphic Designer")
st.write("- Build impactful tech solutions")

st.info("💡 Fun fact: I enjoy learning new frameworks and experimenting with creative projects!")
