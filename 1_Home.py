import streamlit as st

st.set_page_config(page_title="Home", page_icon="🏠", layout="wide")

home_css = """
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

/* Header styling */
h2 {
    color: #f0f0f0;
    font-family: 'Verdana', sans-serif;
    text-align: center;
}

/* Paragraph text */
[data-testid="stMarkdownContainer"] {
    font-size: 1.1em;
    line-height: 1.6;
}

/* Image styling */
img {
    border-radius: 10px;
    margin: 20px auto;
    display: block;
}

/* Success box styling */
[data-testid="stSuccess"] {
    background-color: #2c3e50;
    color: #ffffff;
    border-radius: 8px;
    padding: 12px;
    font-size: 1.1em;
    text-align: center;
}
</style>
"""
st.markdown(home_css, unsafe_allow_html=True)


st.title("🏠 Welcome to My Portfolio")
st.header("Hi, I'm Aina Bulalacao 👋")
st.write("Computer Science Student | A Creator of new Ideas | Product Endorser")


from PIL import Image, ImageEnhance

img = Image.open("IMG20251115112821_031013.jpg")

img = img.resize((200, 100))

enhancer = ImageEnhance.Brightness(img)
img = enhancer.enhance(1.2)

st.image(img, caption="Adjusted Portfolio Banner", use_column_width=True)


st.markdown("""
Welcome to my portfolio!  
Here you’ll find details about my background, skills, and projects.  
Use the sidebar to explore each section.
""")

st.success("✨ Tip: Start by checking out the About page to learn more about me!")
