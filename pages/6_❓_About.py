import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="❓",
)

st.title("About")

with open("README.md", "r") as f:
    readme_content = f.read()

st.markdown(readme_content)
