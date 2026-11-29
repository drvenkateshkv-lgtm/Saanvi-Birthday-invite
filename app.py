import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Saanvi's Birthday Invitation", layout="wide")

st.markdown(
    """
    <style>
        #MainMenu, header, footer {visibility: hidden;}
        .block-container {padding: 0; max-width: 100%;}
        iframe {display: block; margin: 0 auto;}
    </style>
    """,
    unsafe_allow_html=True,
)

with open("birthday-invite.html", "r", encoding="utf-8") as f:
    html_code = f.read()

components.html(html_code, height=950, scrolling=True)
