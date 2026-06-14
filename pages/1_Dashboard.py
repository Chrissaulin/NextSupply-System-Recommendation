import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Dashboard - B2B Supply Chain", page_icon="📊", layout="wide")

# Mendapatkan jalur absolut direktori utama proyek (induk dari folder 'pages')
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(BASE_DIR, 'data', 'DataCo_B2B_Indonesia_Preprocessed.csv')
css_path = os.path.join(BASE_DIR, 'assets', 'style.css')

# Load CSS secara aman
if os.path.exists(css_path):
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

@st.cache_data
def load_data():
    if not os.path.exists(data_path):
        st.error(f"⚠️ File tidak ditemukan di lokasi: {data_path}")
        st.stop()
    df = pd.read_csv(data_path)
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

# Eksekusi pemuatan data
df = load_data()

# --- HEADER APP ---
st.title("📊 Supply Chain Monitoring Dashboard")
st.markdown("Ringkasan performa logistik dan distribusi risiko secara *real-time*.")
st.markdown("---")

# --- KPI METRICS ---
col1, col2, col3, col4 = st.columns(4)

total_orders = len(df)
avg_rating = df['Implicit_Rating'].mean()
on_time_mask = df['Delivery Status'].isin(['Advance shipping', 'Shipping on time'])
on_time_rate = (on_time_mask.sum() / total_orders) * 100
cancel_rate = (df['Order Status'] == 'CANCELED').sum() / total_orders * 100

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Average Rating", f"{avg_rating:.2f} ⭐")
col3.metric("On-Time Delivery Rate", f"{on_time_rate:.1f}%")
col4.metric("Cancel Rate", f"{cancel_rate:.1f}%")

st.markdown("---")

# --- VISUALISASI ---
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.markdown("#### 📉 Tren Keterlambatan Pengiriman")
    delay_df = df[df['Late_delivery_risk'] == 1].copy()
    delay_df['Month_Year'] = delay_df['Order Date'].dt.to_period('M').astype(str)
    trend_data = delay_df.groupby('Month_Year').size().reset_index(name='Late Orders')
    
    fig1 = px.line(trend_data, x='Month_Year', y='Late Orders', markers=True)
    fig1.update_traces(line_color='#48CAE4')
    fig1.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color="white")
    st.plotly_chart(fig1, use_container_width=True)

with col_chart2:
    st.markdown("#### 🛡️ Distribusi Supplier Berdasarkan Risk Level")
    risk_data = df.groupby('Risk_Level')['Supplier_Name'].nunique().reset_index(name='Jumlah Supplier')
    color_map = {'Low Risk': '#06d6a0', 'Medium Risk': '#ffd166', 'High Risk': '#ef476f'}
    
    fig2 = px.pie(risk_data, names='Risk_Level', values='Jumlah Supplier', 
                  color='Risk_Level', color_discrete_map=color_map, hole=0.4)
    fig2.update_layout(plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)', font_color="white")
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# --- TABEL TOP 5 SUPPLIER ---
st.markdown("#### 🏆 Top 5 Supplier Terbaik (Berdasarkan Rating & Volume)")
top_suppliers = df.groupby('Supplier_Name').agg(
    Total_Transaksi=('Order Id', 'count'),
    Rata_rata_Rating=('Implicit_Rating', 'mean')
).reset_index()

top_suppliers = top_suppliers[top_suppliers['Total_Transaksi'] > 20]
top_suppliers = top_suppliers.sort_values(by=['Rata_rata_Rating', 'Total_Transaksi'], ascending=[False, False]).head(5)
top_suppliers['Rata_rata_Rating'] = top_suppliers['Rata_rata_Rating'].round(2)

st.dataframe(top_suppliers, use_container_width=True, hide_index=True)