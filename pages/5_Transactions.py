import streamlit as st
import pandas as pd
from utils.style import apply_style
import os

st.set_page_config(page_title="Transactions", layout="wide")
apply_style()

if 'user' not in st.session_state or not st.session_state['user']:
    st.warning("Login required.")
    st.stop()

if st.session_state['user'].role != 'librarian':
    st.error("Access Denied.")
    st.stop()

st.title("Transaction Logs")

if os.path.exists("transactions.csv"):
    df = pd.read_csv("transactions.csv")
    st.dataframe(df, use_container_width=True)
else:
    st.info("No transactions logged yet.")
