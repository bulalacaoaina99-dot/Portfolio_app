import streamlit as st

st.set_page_config(page_title="Contact", page_icon="📞", layout="wide")

# Custom CSS
contact_css = """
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
[data-testid="stTextInput"], [data-testid="stTextArea"] {
    background-color: #2c3e50;
    color: #ffffff;
    border-radius: 5px;
}
[data-testid="stButton"] {
    background-color: #34495e;
    color: #ffffff;
}
</style>
"""
st.markdown(contact_css, unsafe_allow_html=True)

# Content
st.title("📞 Contact Me")

name = st.text_input("Name")
email = st.text_input("Email")
message = st.text_area("Message")

if st.button("Send"):
    if name and email and message:
        st.success("Message sent successfully! ✅")
    else:
        st.error("Please fill all fields.")

st.markdown("### 🌐 Social Links")
st.write("- GitHub: https://github.com/yourusername")
st.write("- Facebook: https://facebook.com/yourprofile")
