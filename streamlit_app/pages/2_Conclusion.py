"""
pages/2_Conclusion.py
Model comparison.
"""

import pandas as pd
import streamlit as st

from utils import BASE_DIR

st.title("Conclusion")
results = pd.read_csv(BASE_DIR / "model_comparison.csv")
st.dataframe(results.round(3))
st.write(f"Lowest test MAE: **{results.sort_values('MAE').iloc[0]['Model']}**. "
         "The naive baseline means tomorrow's close equals today's close.")
