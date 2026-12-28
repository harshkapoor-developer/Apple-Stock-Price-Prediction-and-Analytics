"""
pages/1_EDA.py
Price, moving average and volume.
"""

import streamlit as st

from utils import load_data

st.title("Exploratory Data Analysis")
df = load_data()

days = st.slider("Moving average (days)", 2, 30, 5)
df["Moving average"] = df["Close"].rolling(days).mean()
st.line_chart(df[["Close", "Moving average"]])
st.bar_chart(df["Volume"])
