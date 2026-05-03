import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Analisis Sawit 2026", layout="wide")

st.title("📊 Dashboard Fundamental Sawit Indonesia")

# Sidebar untuk input API Key
api_key = st.sidebar.text_input("Masukkan FMP API Key Anda", type="password")
st.sidebar.markdown("[Dapatkan API Key Gratis di Sini](https://site.financialmodelingprep.com/developer/docs)")

# Daftar saham sawit utama
tickers = ["AALI.JK", "LSIP.JK", "TAPG.JK", "SIMP.JK", "DSNG.JK"]

def fetch_data(ticker, key):
    url = f"https://financialmodelingprep.com/api/v3/ratios-ttm/{ticker}?apikey={key}"
    res = requests.get(url).json()
    return res[0] if res else None

if api_key:
    data_points = []
    for t in tickers:
        raw = fetch_data(t, api_key)
        if raw:
            data_points.append({
                "Emiten": t.replace(".JK", ""),
                "Profit Margin (%)": round(raw.get('netProfitMarginTTM', 0) * 100, 2),
                "ROA (%)": round(raw.get('returnOnAssetsTTM', 0) * 100, 2),
                "Debt to Equity": round(raw.get('debtEquityRatioTTM', 0), 2),
                "Current Ratio": round(raw.get('currentRatioTTM', 0), 2)
            })
    
    if data_points:
        df = pd.DataFrame(data_points)
        # Highlight pemenang
        st.subheader("🏆 Perbandingan Metrik Utama")
        st.dataframe(df.style.highlight_max(subset=['Profit Margin (%)', 'ROA (%)'], color='#2ecc71')
                             .highlight_min(subset=['Debt to Equity'], color='#2ecc71'))
    else:
        st.error("Data tidak ditemukan. Pastikan API Key benar.")
else:
    st.info("Silakan masukkan API Key di sebelah kiri untuk memulai.")
