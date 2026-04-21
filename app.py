import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px

st.set_page_config(
    page_title="Stock Market Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------- Custom CSS --------
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg,#0f172a, #1e3a8a);
        color: white;
    }

    h1, h2, h3, h4 {
        color: #e2e8f0;
        font-family: 'Segoe UI', sans-serif;
    }

    label, .stTextInput label {
        color: #e2e8f0 !important;
        font-weight: 600;
    }

    .stTextInput > div > div > input {
        background-color: #1e293b;
        color: white;
        border: 1px solid #3b82f6;
        border-radius: 8px;
    }

    div[data-testid="stMetric"] {
        background-color: #1e293b;
        padding: 15px;
        border-radius: 12px;
        border: 1px solid #334155;
    }
    </style>
""", unsafe_allow_html=True)



# -------- Title --------
st.title("📊 Stock Market Dashboard")

# -------- User Inputs --------
col1, col2, col3 = st.columns([1.2, 1, 1])

with col1:
    stock = st.text_input("Enter Stock Symbol", "AAPL")

with col2:
    start_date = st.date_input("Start Date", pd.to_datetime("2020-01-01"))

with col3:
    end_date = st.date_input("End Date", pd.to_datetime("2024-01-01"))

# -------- Download Data --------
df = yf.download(stock, start=start_date, end=end_date)

if df.empty:
    st.error("No data found. Please check the stock symbol or date range.")
    st.stop()

# Handle MultiIndex columns
if isinstance(df.columns, pd.MultiIndex):
    df.columns = df.columns.get_level_values(0)

df = df.reset_index()

# -------- Calculations --------
df["MA20"] = df["Close"].rolling(window=20).mean()
df["Returns"] = df["Close"].pct_change()

# -------- Raw Data --------
st.subheader("Raw Data")
st.dataframe(df.tail(), use_container_width=True)

# -------- KPI Cards --------
st.subheader("Key Metrics")
k1, k2, k3, k4 = st.columns(4)

latest_close = df["Close"].iloc[-1]
avg_return = df["Returns"].mean()
volatility = df["Returns"].std()
avg_volume = df["Volume"].mean()

k1.metric("Latest Close", f"{latest_close:.2f}")
k2.metric("Average Return", f"{avg_return:.4f}")
k3.metric("Volatility", f"{volatility:.4f}")
k4.metric("Average Volume", f"{avg_volume:,.0f}")

# -------- Plotly Theme --------
plot_bg = "#0f172a"
paper_bg = "#0f172a"
font_color = "#e2e8f0"
grid_color = "#334155"

# -------- Closing Price Trend --------
st.subheader("📈 Closing Price Trend")

fig_close = go.Figure()
fig_close.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["Close"],
        mode="lines",
        name="Close Price",
        line=dict(color="#3b82f6", width=3)
    )
)

fig_close.update_layout(
    title="Closing Price",
    xaxis_title="Date",
    yaxis_title="Price",
    template="plotly_dark",
    plot_bgcolor=plot_bg,
    paper_bgcolor=paper_bg,
    font=dict(color=font_color),
    xaxis=dict(showgrid=True, gridcolor=grid_color),
    yaxis=dict(showgrid=True, gridcolor=grid_color),
    hovermode="x unified"
)

st.plotly_chart(fig_close, use_container_width=True)

# -------- Moving Average --------
st.subheader("📉 Moving Average (20 Days)")

fig_ma = go.Figure()
fig_ma.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["Close"],
        mode="lines",
        name="Close Price",
        line=dict(color="#3b82f6", width=2.5)
    )
)
fig_ma.add_trace(
    go.Scatter(
        x=df["Date"],
        y=df["MA20"],
        mode="lines",
        name="MA20",
        line=dict(color="#f59e0b", width=2.5)
    )
)

fig_ma.update_layout(
    title="Close Price vs 20-Day Moving Average",
    xaxis_title="Date",
    yaxis_title="Price",
    template="plotly_dark",
    plot_bgcolor=plot_bg,
    paper_bgcolor=paper_bg,
    font=dict(color=font_color),
    xaxis=dict(showgrid=True, gridcolor=grid_color),
    yaxis=dict(showgrid=True, gridcolor=grid_color),
    hovermode="x unified"
)

st.plotly_chart(fig_ma, use_container_width=True)

# -------- Volume --------
st.subheader("📊 Trading Volume")

fig_volume = go.Figure()
fig_volume.add_trace(
    go.Bar(
        x=df["Date"],
        y=df["Volume"],
        name="Volume",
        marker_color="#64748b"
    )
)

fig_volume.update_layout(
    title="Trading Volume",
    xaxis_title="Date",
    yaxis_title="Volume",
    template="plotly_dark",
    plot_bgcolor=plot_bg,
    paper_bgcolor=paper_bg,
    font=dict(color=font_color),
    xaxis=dict(showgrid=True, gridcolor=grid_color),
    yaxis=dict(showgrid=True, gridcolor=grid_color),
    hovermode="x unified"
)

st.plotly_chart(fig_volume, use_container_width=True)

# -------- Daily Returns Distribution --------
st.subheader("📉 Daily Returns Distribution")

fig_returns = px.histogram(
    df.dropna(),
    x="Returns",
    nbins=50,
    title="Returns Distribution"
)

fig_returns.update_traces(marker_color="#22c55e")
fig_returns.update_layout(
    template="plotly_dark",
    plot_bgcolor=plot_bg,
    paper_bgcolor=paper_bg,
    font=dict(color=font_color),
    xaxis=dict(showgrid=True, gridcolor=grid_color),
    yaxis=dict(showgrid=True, gridcolor=grid_color)
)

st.plotly_chart(fig_returns, use_container_width=True)