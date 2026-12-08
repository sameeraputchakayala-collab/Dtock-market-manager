# task1_stock_dashboard.py
# Run: streamlit run task1_stock_dashboard.py
import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

st.title("Stock Market Dashboard")

symbol = st.text_input("Stock Symbol (Ex: RELIANCE.NS, AAPL, TCS.NS)", "RELIANCE.NS")
period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y", "5y"])

if st.button("Show Chart"):
    data = yf.download(symbol, period=period)
    if data.empty:
        st.error("Symbol dorakaledu. Correct symbol ivvu.")
    else:
        st.write(data.tail())
        fig, ax = plt.subplots()
        ax.plot(data.index, data['Close'])
        ax.set_title(f"{symbol} - Closing Price")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price")
        st.pyplot(fig)

        # Simple profit / loss
        start = float(data['Close'].iloc[0])
        end = float(data['Close'].iloc[-1])
        change = ((end - start) / start) * 100
        st.success(f"Change: {change:.2f}%")
