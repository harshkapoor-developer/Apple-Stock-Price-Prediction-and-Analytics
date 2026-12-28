"""
Home.py - Introduction page.
Run with:  python -m streamlit run Home.py
"""

import streamlit as st
from utils import load_data, STOCK_NAME

st.set_page_config(page_title="Stock Price Project", layout="wide")
df = load_data()
st.title(f"{STOCK_NAME} Stock Price Project")
st.warning("For learning only. This is not investment advice.")
col1, col2, col3 = st.columns(3)
col1.metric("Trading days", len(df))
col2.metric("Last close", f"{df['Close'].iloc[-1]:.2f}")
col3.metric("Last date", str(df.index[-1].date()))
st.dataframe(df.tail(10))
