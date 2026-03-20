import streamlit as st
import streamlit.components.v1 as components
from pathlib import Path


st.set_page_config(page_title="Maison Performance Dashboard", layout="wide")

st.title("Maison Performance Dashboard")
st.caption("Static (synthetic) LVMH-inspired executive dashboard hosted via Streamlit.")

html_path = Path(__file__).with_name("lvmh_static_dashboard.html")
html = html_path.read_text(encoding="utf-8")

height = st.slider("Embed height", min_value=750, max_value=2400, value=1300, step=50)

components.html(html, height=height, scrolling=True)

