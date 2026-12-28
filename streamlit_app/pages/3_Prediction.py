"""
pages/3_Prediction.py
Next day prediction from the last 10 closes.
"""

import joblib
import streamlit as st
from tensorflow.keras.models import load_model

from utils import BASE_DIR, load_data


@st.cache_resource
def load():
    return load_model(BASE_DIR / "stock_rnn.keras"), joblib.load(BASE_DIR / "scaler.pkl")


st.title("Next Day Prediction")
df = load_data()
model, scaler = load()

if st.button("Predict"):
    window = scaler.transform(df["Close"].values[-10:].reshape(-1, 1)).reshape(1, 10, 1)
    price = scaler.inverse_transform(model.predict(window, verbose=0))[0, 0]
    col1, col2 = st.columns(2)
    col1.metric("RNN prediction", f"{price:.2f}")
    col2.metric("Naive baseline (last close)", f"{df['Close'].iloc[-1]:.2f}")
    st.caption("In testing, the naive baseline was more accurate than the RNN.")
