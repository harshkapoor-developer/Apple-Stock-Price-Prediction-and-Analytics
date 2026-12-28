# Apple Stock Price Prediction & Analytics
A machine learning and deep learning project for analyzing Apple Inc. (AAPL) historical stock prices and predicting the next trading day's closing price.
## Live Application
[Open Live Streamlit App](https://apple-stock-price-prediction-by-harsh-kapoor.streamlit.app/)
## Annotated Jupyter Notebooks
All notebooks contain step-by-step explanations, code, and analysis.
1. [01 - Data Ingestion & SQLite Storage](01_Data_Ingestion_Annotated.ipynb)
2. [02 - Stock Exploratory Data Analysis](02_Stock_EDA_Annotated.ipynb)
3. [03 - Machine Learning Models](03_ML_Models_Annotated.ipynb)
4. [04 - SimpleRNN Deep Learning Model](04_RNN_Model_Annotated.ipynb)
5. [05 - Next Trading Day Prediction](05_Prediction_Annotated.ipynb)
## Dataset
- Company: Apple Inc.
- Ticker: AAPL
- Source: Yahoo Finance
- Historical period: 5 years
- Records: 1,255
- Features: Open, High, Low, Close, Volume
## Project Workflow
1. Data Ingestion and SQLite Storage
2. Exploratory Data Analysis
3. Machine Learning Models
4. SimpleRNN Deep Learning Model
5. Next Trading Day Price Prediction
## Model Performance
| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| Linear Regression | 3.54 | 4.84 | 0.980 |
| Naive Baseline | 3.56 | 4.85 | 0.980 |
| SimpleRNN | 4.95 | 6.41 | 0.965 |
| Decision Tree | 30.99 | 40.13 | -0.375 |
| Random Forest | 31.45 | 40.59 | -0.406 |
| KNN | 32.80 | 41.71 | -0.485 |
Linear Regression achieved the lowest MAE, slightly outperforming the Naive Baseline. SimpleRNN performed less accurately, while Decision Tree, Random Forest and KNN showed poor test performance.
## Run Streamlit App
    pip install -r streamlit_app/requirements.txt
    streamlit run streamlit_app/Home.py
## Technologies
Python, Pandas, NumPy, Scikit-learn, TensorFlow, Keras, Matplotlib, Seaborn, SQLite, Streamlit, yfinance.
## Disclaimer
This project is for educational and research purposes only. Stock predictions are not guaranteed and should not be used as financial advice.
