"""
utils.py
Shared helpers for the stock Streamlit app.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
# Change this if you switch to another stock.
STOCK_NAME = "Apple (AAPL)"


@st.cache_data
def load_data():
    """Loads the prices in time order."""
    return pd.read_csv(BASE_DIR / "stock_data.csv", index_col=0, parse_dates=True).sort_index()

