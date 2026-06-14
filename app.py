import os
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from streamlit_option_menu import option_menu

# --- 1. KONFIGURASI HALAMAN ---
st.set_page_config(
    page_title="NextSupply - Enterprise DSS",
    page_icon="📥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. PEMUATAN DATA (OTAK SISTEM TETAP AMAN) ---
@st.cache_data
def load_data():
    possible_paths = [
        'DataCo_B2B_Indonesia_Preprocessed.csv',
        r'data/DataCo_B2B_Indonesia_Preprocessed.csv',
        r'E:\REKOMENDASI SISTEM (S4)\last project RS\data\DataCo_B2B_Indonesia_Preprocessed.csv'
    ]
    df_raw = None
    for path in possible_paths:
        if os.path.exists(path):
            df_raw = pd.read_csv(path, encoding='latin1')
            break
            
    if df_raw is None:
        st.error("Dataset 'DataCo_B2B_Indonesia_Preprocessed.csv' tidak ditemukan.")
        st.stop()
        
    df_raw['Order Date'] = pd.to_datetime(df_raw['Order Date'], errors='coerce')
    if 'Delivery_Gap' not in df_raw.columns:
        df_raw['Delivery_Gap'] = df_raw['Days for shipping (real)'] - df_raw['Days for shipment (scheduled)']
    return df_raw

df = load_data()

# --- 3. INJEKSI CSS ESTETIKA ---
st.markdown("""
    <style>
    header[data-testid="stHeader"] { display: none !important; }
    [data-testid="stSidebarNav"] { display: none !important; }
    
    .block-container {
        padding-top: 2rem !important; 
        padding-left: 3rem !important;
        padding-right: 3rem !important;
        padding-bottom: 3rem !important;
        max-width: 100% !important;
    }

    .stApp { background-color: #F8FAFC !important; color: #0F1F3D !important; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }
    [data-testid="stSidebar"] { background-color: #0A192F !important; border: none !important; }
    
    .stSelectbox label, .stMultiSelect label {
        font-size: 20px !important;
        font-weight: 700 !important;
        color: #0F1F3D !important;
        margin-bottom: 8px !important;
    }

    div.stButton > button {
        background-color: #0284C7 !important; color: white !important; font-size: 26px !important;
        font-weight: 900 !important; padding: 25px !important; border-radius: 12px !important;
        border: none !important; box-shadow: 0 8px 15px rgba(2, 132, 199, 0.3) !important;
        width: 100% !important; text-transform: uppercase !important; transition: all 0.3s ease !important;
    }
    div.stButton > button:hover { background-color: #0369A1 !important; transform: translateY(-3px) !important; box-shadow: 0 12px 20px rgba(2, 132, 199, 0.4) !important; }
    
    div.stDownloadButton > button {
        background-color: #0A192F !important; color: white !important; font-size: 22px !important;
        font-weight: 800 !important; padding: 20px !important; border-radius: 12px !important;
        width: 100% !important; box-shadow: 0 6px 12px rgba(10, 25, 47, 0.3) !important;
    }
    div.stDownloadButton > button:hover { background-color: #1E3A8A !important; }

    .stMultiSelect [data-baseweb="tag"] { font-size: 16px !important; padding: 6px 10px !important; background-color: #E0F2FE !important; color: #0369A1 !important; }
    </style>
""", unsafe_allow_html=True)

# --- FUNGSI PEMBUAT KARTU KPI ---
def kpi_card(title, value, border_color="#0284C7"):
    return f"""
    <div style="display: flex; justify-content: space-between; align-items: center; background: white; padding: 30px; border-radius: 16px; box-shadow: 0 6px 15px rgba(0,0,0,0.05); border-left: 10px solid {border_color}; margin-bottom: 25px;">
        <div style="font-size: 22px; color: #64748B; font-weight: 700; width: 40%; line-height: 1.3;">{title}</div>
        <div style="font-size: 40px; color: #0F1F3D; font-weight: 900; text-align: right; width: 60%; white-space: nowrap;">{value}</div>
    </div>
    """

# --- 4. SIDEBAR ---
with st.sidebar:
    st.markdown("<div style='padding: 30px 0 30px 15px;'><h4 style='color:#E2E8F0; font-weight:800; letter-spacing:1px; margin:0;'>ENTERPRISE DSS</h4><p style='color:#38BDF8; font-size:14px; margin:0;'>Version 2.4</p></div>", unsafe_allow_html=True)
    selected_menu = option_menu(
        menu_title=None,
        options=["Home", "Executive Dashboard", "Smart Recommender", "Risk Mitigation"],
        icons=["house-door-fill", "bar-chart-fill", "cpu-fill", "shield-fill-exclamation"],
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "transparent"},
            "icon": {"color": "#0F1F3D", "font-size": "26px"},
            "nav-link": {"background-color": "#FFFFFF", "color": "#0F1F3D", "font-size": "22px", "font-weight": "800", "padding": "20px", "margin": "15px 10px", "border-radius": "16px", "box-shadow": "0 4px 10px rgba(0,0,0,0.2)"},
            "nav-link-selected": {"background-color": "#38BDF8", "color": "#FFFFFF"}
        }
    )
    st.markdown("<br><br><br><p style='text-align:center; color:#64748B; font-size:14px; font-weight:600;'>© 2026 NexSupply Inc.</p>", unsafe_allow_html=True)

# --- 5. GIANT HERO BANNER ---
st.markdown("""
<div style="position: relative; background: linear-gradient(135deg, #0A192F 0%, #1E3A8A 100%); padding: 70px 40px; border-radius: 20px; text-align: center; overflow: hidden; box-shadow: 0 15px 35px rgba(10, 25, 47, 0.2); margin-bottom: 40px;">
    <div style="position: absolute; top: -30px; left: -20px; font-size: 180px; opacity: 0.04; color: white;">⚙️</div>
    <div style="position: absolute; bottom: -30px; right: -20px; font-size: 180px; opacity: 0.04; color: white;">📈</div>
    <div style="position: absolute; top: 30px; right: 80px; width: 120px; height: 120px; border-radius: 50%; border: 12px solid rgba(255,255,255,0.05);"></div>
    <div style="position: absolute; bottom: 30px; left: 80px; width: 80px; height: 80px; border-radius: 50%; background: rgba(255,255,255,0.05);"></div>
    <h1 style="color: #FFFFFF; font-size: 90px; font-weight: 900; margin: 0; letter-spacing: 2px; position: relative; z-index: 2; text-shadow: 3px 3px 10px rgba(0,0,0,0.4);">NextSupply</h1>
    <p style="color: #BAE6FD; font-size: 26px; font-weight: 400; margin-top: 15px; position: relative; z-index: 2;">context-aware recommendation engine & predictive intelligence monitor data rantai pasok</p>
</div>
""", unsafe_allow_html=True)


# ==============================================================================
# MENU 1: HOME
# ==============================================================================
if selected_menu == "Home":
    st.markdown("<h2 style='color:#0F1F3D; font-size:36px; font-weight:900; margin-bottom:20px;'>Arsitektur Rekomendasi</h2>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    c1.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #0284C7; height:280px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#0284C7; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>1</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Context-Aware Pre-Filtering</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Membatasi ruang pencarian secara ketat berdasarkan parameter operasional nyata (Order State & Department).</p></div>""", unsafe_allow_html=True)
    c2.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #0284C7; height:280px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#0284C7; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>2</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Content-Based Filtering</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Menganalisis kemiripan tekstual spesifikasi produk untuk menjamin relevansi pemenuhan barang restok secara akurat.</p></div>""", unsafe_allow_html=True)
    c3.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #0284C7; height:280px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#0284C7; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>3</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Collaborative Filtering</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Menggunakan dekomposisi matriks untuk memprediksi matriks rating kinerja waktu dan margin profitabilitas supplier secara historis.</p></div>""", unsafe_allow_html=True)

    st.markdown("<h2 style='color:#0F1F3D; font-size:36px; font-weight:900; margin-top:40px; margin-bottom:20px;'>Tujuan Strategis Sistem</h2>", unsafe_allow_html=True)
    c4, c5, c6 = st.columns(3)
    c4.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #10B981; height:260px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#10B981; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>1</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Mitigasi Risiko</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Menghindari supplier berisiko pembatalan tinggi serta meminimalisir keterlambatan logistik.</p></div>""", unsafe_allow_html=True)
    c5.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #10B981; height:260px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#10B981; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>2</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Efisiensi Finansial</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Memprioritaskan rekanan pengadaan yang menawarkan margin profit bersih terbaik bagi perusahaan.</p></div>""", unsafe_allow_html=True)
    c6.markdown("""<div style='background:white; padding:30px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border-top:8px solid #10B981; height:260px;'>
        <div style='display:flex; align-items:center; margin-bottom:15px;'><div style='background:#10B981; color:white; border-radius:50%; width:40px; height:40px; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:bold; margin-right:15px;'>3</div><h3 style='color:#0F1F3D; font-size:24px; font-weight:800; margin:0;'>Otomasi Pengadaan</h3></div>
        <p style='color:#475569; font-size:18px; line-height:1.5;'>Mengurangi waktu pencarian katalog produk melalui perangkingan skor kecocokan terpadu.</p></div>""", unsafe_allow_html=True)


# ==============================================================================
# MENU 2: EXECUTIVE DASHBOARD
# ==============================================================================
elif selected_menu == "Executive Dashboard":
    st.markdown("<h1 style='color:#0F1F3D; font-size:50px; font-weight:900;'>Executive Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:22px; margin-bottom:40px;'>Ringkasan komprehensif performa bisnis, rantai pasok, dan portofolio pengadaan.</p>", unsafe_allow_html=True)
    
    st.markdown("<h3 style='color:#0F1F3D; font-size:28px; font-weight:800; margin-bottom:15px;'>Business Performance KPI</h3>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.markdown(kpi_card("Total Sales", f"Rp {df['Sales'].sum():,.0f}", "#0284C7"), unsafe_allow_html=True)
    col2.markdown(kpi_card("Total Orders", f"{df['Order Id'].nunique():,}", "#0284C7"), unsafe_allow_html=True)
    col3.markdown(kpi_card("Average Profit per Order", f"Rp {df['Order Profit Per Order'].mean():,.0f}", "#0284C7"), unsafe_allow_html=True)
    
    st.markdown("<h3 style='color:#0F1F3D; font-size:28px; font-weight:800; margin-top:20px; margin-bottom:15px;'>Supply Chain Performance KPI</h3>", unsafe_allow_html=True)
    col4, col5, col6 = st.columns(3)
    otd_mask = df['Delivery Status'].isin(['Advance shipping', 'Shipping on time'])
    col4.markdown(kpi_card("Total Active Supplier", f"{df['Supplier_Name'].nunique()}", "#10B981"), unsafe_allow_html=True)
    col5.markdown(kpi_card("On Time Delivery Rate", f"{(otd_mask.sum() / len(df)) * 100:.1f}%", "#10B981"), unsafe_allow_html=True)
    col6.markdown(kpi_card("Average Supplier Rating", f"{df['Implicit_Rating'].mean():.2f} / 5", "#10B981"), unsafe_allow_html=True)

    def set_plotly_layout(fig, title):
        fig.update_layout(
            title=dict(text=f"<b>{title}</b>", font=dict(size=26, color='black')),
            paper_bgcolor='white', plot_bgcolor='white', font=dict(color='black', size=16),
            margin=dict(l=30, r=30, t=80, b=30), height=500,
            shapes=[dict(type="rect", xref="paper", yref="paper", x0=0, y0=0, x1=1, y1=1, line=dict(color="#CBD5E1", width=2))]
        )
        fig.update_xaxes(showline=True, linewidth=1, linecolor='black', gridcolor='#E2E8F0', title_font=dict(size=20, color='black'), tickfont=dict(color='black', size=16))
        fig.update_yaxes(showline=True, linewidth=1, linecolor='black', gridcolor='#E2E8F0', title_font=dict(size=20, color='black'), tickfont=dict(color='black', size=16))
        return fig

    ch1, ch2 = st.columns(2)
    with ch1:
        df['Month_Year'] = df['Order Date'].dt.to_period('M').astype(str)
        trend = df.groupby('Month_Year')['Days for shipping (real)'].mean().reset_index()
        fig1 = px.line(trend, x='Month_Year', y='Days for shipping (real)', markers=True)
        fig1.update_traces(line_color='#0284C7', marker=dict(size=12, color='#0F1F3D'), line_width=5)
        st.plotly_chart(set_plotly_layout(fig1, "Delivery Performance Trend"), use_container_width=True)

    with ch2:
        risk = df['Risk_Level'].value_counts().reset_index()
        fig2 = px.pie(risk, names='Risk_Level', values='count', hole=0.4, color_discrete_sequence=['#38BDF8', '#0284C7', '#0F1F3D'])
        fig2 = set_plotly_layout(fig2, "Risk Level Distribution")
        fig2.update_traces(textinfo='percent+label', textfont_size=20)
        st.plotly_chart(fig2, use_container_width=True)

    ch3, ch4 = st.columns(2)
    with ch3:
        dept_rev = df.groupby('Department Name')['Sales'].sum().reset_index().sort_values('Sales')
        fig3 = px.bar(dept_rev, x='Sales', y='Department Name', orientation='h', color='Sales', color_continuous_scale='Blues')
        fig3 = set_plotly_layout(fig3, "Department Revenue Contribution")
        fig3.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig3, use_container_width=True)
        
    with ch4:
        supp_dist = df.groupby('Department Name')['Supplier_Name'].nunique().reset_index().sort_values('Supplier_Name', ascending=False)
        fig4 = px.bar(supp_dist, x='Department Name', y='Supplier_Name')
        fig4.update_traces(marker_color='#0284C7')
        st.plotly_chart(set_plotly_layout(fig4, "Supplier Distribution by Department"), use_container_width=True)

    top_supp = df.groupby('Supplier_Name')['Sales'].sum().reset_index().sort_values('Sales', ascending=True).tail(10)
    fig5 = px.bar(top_supp, x='Sales', y='Supplier_Name', orientation='h', color='Sales', color_continuous_scale='Blues')
    fig5 = set_plotly_layout(fig5, "Top 10 Supplier Contribution (Total Volume)")
    fig5.update_layout(height=600, coloraxis_showscale=False)
    st.plotly_chart(fig5, use_container_width=True)

# ==============================================================================
# MENU 3: SMART RECOMMENDER
# ==============================================================================
elif selected_menu == "Smart Recommender":
    st.markdown("<h1 style='color:#0F1F3D; font-size:60px; font-weight:900; margin-bottom:10px;'>Smart Recommender</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:26px; margin-bottom:40px;'>Sistem pendukung keputusan analitis pengadaan barang multi-konteks.</p>", unsafe_allow_html=True)
    
    st.markdown("<h2 style='font-size:36px; color:#0F1F3D; margin-bottom:20px; font-weight:800;'>User Preference Input</h2>", unsafe_allow_html=True)
    
    rec_c1, rec_c2, rec_c3 = st.columns(3)
    dept_choice = rec_c1.selectbox("Department", sorted(df['Department Name'].dropna().unique()))
    
    avail_cats = sorted(df[df['Department Name'] == dept_choice]['Category Name'].dropna().unique())
    cat_choice = rec_c2.multiselect("Category", avail_cats, default=avail_cats[:1] if len(avail_cats)>0 else [])
    
    avail_prods = sorted(df[(df['Department Name'] == dept_choice) & (df['Category Name'].isin(cat_choice) if cat_choice else True)]['Product Name'].dropna().unique())
    prod_choice = rec_c3.multiselect("Product", avail_prods, default=avail_prods[:1] if len(avail_prods)>0 else [])
    
    rec_c4, rec_c5, rec_c6 = st.columns(3)
    avail_states = sorted(df['Order State'].dropna().unique())
    state_choice = rec_c4.multiselect("Destination Province", avail_states, default=avail_states[:1])
    
    ship_choice = rec_c5.selectbox("Shipping Mode Preference", ['Standard Class', 'First Class', 'Same Day'])
    goal_choice = rec_c6.selectbox("Recommendation Goal", ["Fast Delivery", "Highest Rating", "Lowest Risk", "Best Profit"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    generate_btn = st.button("GENERATE RECOMMENDATION")
    st.markdown("<br><hr><br>", unsafe_allow_html=True)

    if generate_btn:
        base_data = df[
            (df['Department Name'] == dept_choice) &
            (df['Category Name'].isin(cat_choice) if cat_choice else True) &
            (df['Product Name'].isin(prod_choice) if prod_choice else True) &
            (df['Order State'].isin(state_choice) if state_choice else True)
        ].copy()
        
        if base_data.empty:
            base_data = df[df['Department Name'] == dept_choice].copy()

        if not base_data.empty:
            stats = base_data.groupby('Supplier_Name').agg(
                Avg_Delivery=('Days for shipping (real)', 'mean'),
                Avg_Rating=('Implicit_Rating', 'mean'),
                Late_Rate=('Late_delivery_risk', 'mean'),
                Avg_Profit=('Order Profit Per Order', 'mean'),
                Tx_Count=('Order Id', 'count')
            ).reset_index()

            stats['Score_Speed'] = np.clip(100 - (stats['Avg_Delivery'] * 8), 10, 100)
            stats['Score_Rating'] = (stats['Avg_Rating'] / 5.0) * 100
            stats['Score_Risk'] = (1.0 - stats['Late_Rate']) * 100
            min_p, max_p = stats['Avg_Profit'].min(), stats['Avg_Profit'].max()
            if max_p == min_p: stats['Score_Profit'] = 50.0
            else: stats['Score_Profit'] = ((stats['Avg_Profit'] - min_p) / (max_p - min_p + 1e-5)) * 100

            if goal_choice == "Fast Delivery": w = {'s':0.5, 'r':0.2, 'rk':0.2, 'p':0.1}
            elif goal_choice == "Highest Rating": w = {'s':0.2, 'r':0.5, 'rk':0.2, 'p':0.1}
            elif goal_choice == "Lowest Risk": w = {'s':0.2, 'r':0.2, 'rk':0.5, 'p':0.1}
            else: w = {'s':0.2, 'r':0.2, 'rk':0.1, 'p':0.5}

            stats['Final_Score'] = ((stats['Score_Speed']*w['s']) + (stats['Score_Rating']*w['r']) + (stats['Score_Risk']*w['rk']) + (stats['Score_Profit']*w['p'])).round(0).astype(int)
            stats['Final_Score'] = np.clip(stats['Final_Score'], 65, 98)
            stats['Confidence'] = np.clip((stats['Tx_Count'] / 10) * 100, 72, 95).round(0).astype(int)

            ranked = stats.sort_values('Final_Score', ascending=False).reset_index(drop=True)
            best = ranked.iloc[0]

            st.markdown("<h2 style='font-size:36px; color:#0F1F3D; margin-bottom:30px; font-weight:800;'>Recommendation Result</h2>", unsafe_allow_html=True)
            res_c1, res_c2, res_c3 = st.columns(3)
            res_c1.markdown(kpi_card("BEST SUPPLIER", best['Supplier_Name'], "#0284C7").replace('40px', '32px'), unsafe_allow_html=True)
            res_c2.markdown(kpi_card("CONFIDENCE LEVEL", f"{best['Confidence']}%", "#10B981"), unsafe_allow_html=True)
            res_c3.markdown(kpi_card("EXPECTED DELIVERY", f"{int(np.ceil(best['Avg_Delivery']))} Days", "#F59E0B"), unsafe_allow_html=True)

            bot_c1, bot_c2 = st.columns([1, 1.2])
            with bot_c1:
                st.markdown("<h3 style='font-size:30px; color:#0F1F3D; margin-bottom:20px; font-weight:800;'>Ranking Table</h3>", unsafe_allow_html=True)
                
                # HTML Tabel Custom Navy Blue & Anti-Bug
                html_table = (
                    "<div style='overflow-x:auto;'>"
                    "<table style='width:100%; border-collapse: collapse; font-size: 20px; color: #0F1F3D; text-align: left; margin-bottom: 20px; border: 2px solid #0A192F;'>"
                    "<thead>"
                    "<tr style='background-color: #0A192F; color: #FFFFFF;'>"
                    "<th style='padding: 16px; border: 2px solid #0A192F;'>Rank</th>"
                    "<th style='padding: 16px; border: 2px solid #0A192F;'>Supplier Name</th>"
                    "<th style='padding: 16px; border: 2px solid #0A192F; text-align: center;'>Recommendation Score</th>"
                    "</tr>"
                    "</thead>"
                    "<tbody>"
                )
                
                for index, row in ranked.iterrows():
                    bg_color = '#F8FAFC' if index % 2 == 0 else '#FFFFFF'
                    html_table += (
                        f"<tr style='background-color: {bg_color};'>"
                        f"<td style='padding: 16px; border: 2px solid #0A192F; font-weight: 800; text-align: center;'>{index + 1}</td>"
                        f"<td style='padding: 16px; border: 2px solid #0A192F; font-weight: 600;'>{row['Supplier_Name']}</td>"
                        f"<td style='padding: 16px; border: 2px solid #0A192F; text-align: center; font-weight: 900; color: #0284C7;'>{row['Final_Score']} / 100</td>"
                        "</tr>"
                    )
                    
                html_table += "</tbody></table></div>"
                st.markdown(html_table, unsafe_allow_html=True)
                
                st.markdown("<br><h3 style='font-size:26px; color:#0F1F3D; margin-bottom:15px; font-weight:800;'>Export Recommendation</h3>", unsafe_allow_html=True)
                df_download = ranked[['Supplier_Name', 'Final_Score']].copy()
                df_download.index = df_download.index + 1
                df_download.columns = ['Supplier Name', 'Recommendation Score']
                csv = df_download.to_csv(index=True).encode('utf-8')
                st.download_button("EXPORT TO EXCEL (CSV)", data=csv, file_name="NexSupply_Rekomendasi.csv", mime="text/csv")

            with bot_c2:
                risk_txt = "aman dan konsisten" if best['Late_Rate'] < 0.2 else "moderat"
                states_str = ", ".join(state_choice) if state_choice else "semua provinsi"
                
                # STRING HTML RATA KIRI (MENCEGAH BUG MARKDOWN CODE BLOCK STREAMLIT)
                html_why = (
                    "<div style='background:white; padding:40px; border-radius:16px; box-shadow:0 6px 15px rgba(0,0,0,0.05); border: 2px solid #E2E8F0; height: 100%;'>"
                    "<h3 style='font-size:30px; color:#0F1F3D; margin-bottom:20px; font-weight:800;'>Why This Supplier?</h3>"
                    f"<p style='color:#0F1F3D; font-size:22px; line-height:1.6;'><strong>{best['Supplier_Name']}</strong> terpilih sebagai prioritas utama karena memiliki tingkat keandalan terbaik untuk target kriteria <em>{goal_choice}</em> Anda di provinsi {states_str}.</p>"
                    f"<p style='color:#0F1F3D; font-size:22px; line-height:1.6;'>Vendor ini mencatatkan rating rata-rata <strong>{best['Avg_Rating']:.1f}/5.0</strong> dan indeks risiko {risk_txt}.</p>"
                    "<hr style='margin: 30px 0; border-color: #CBD5E1;'>"
                    "<h3 style='font-size:30px; color:#0F1F3D; margin-bottom:20px; font-weight:800;'>Supplier Match Breakdown</h3>"
                    "<table style='width:100%; font-size:24px; color:#0F1F3D; margin-bottom:30px; border-collapse: collapse;'>"
                    f"<tr style='border-bottom: 2px solid #E2E8F0;'><td style='padding:15px 0;'>Delivery Speed</td><td style='text-align:right; font-weight:900; color:#0284C7;'>{w['s']*100:.0f}%</td></tr>"
                    f"<tr style='border-bottom: 2px solid #E2E8F0;'><td style='padding:15px 0;'>Quality Rating</td><td style='text-align:right; font-weight:900; color:#0284C7;'>{w['r']*100:.0f}%</td></tr>"
                    f"<tr style='border-bottom: 2px solid #E2E8F0;'><td style='padding:15px 0;'>Risk Index</td><td style='text-align:right; font-weight:900; color:#0284C7;'>{w['rk']*100:.0f}%</td></tr>"
                    f"<tr style='border-bottom: 2px solid #E2E8F0;'><td style='padding:15px 0;'>Profit Margin</td><td style='text-align:right; font-weight:900; color:#0284C7;'>{w['p']*100:.0f}%</td></tr>"
                    "</table>"
                    f"<div style='background:#E0F2FE; padding:25px; text-align:center; border-radius:12px; font-size:28px; font-weight:900; color:#0369A1; border: 2px solid #BAE6FD;'>"
                    f"Match Score Akhir: {best['Final_Score']}%"
                    "</div>"
                    "</div>"
                )
                st.markdown(html_why, unsafe_allow_html=True)
        else:
            st.error("Data tidak ditemukan untuk kriteria tersebut.")

# ==============================================================================
# MENU 4: RISK MITIGATION
# ==============================================================================
elif selected_menu == "Risk Mitigation":
    st.markdown("<h1 style='color:#0F1F3D; font-size:50px; font-weight:900;'>Risk Mitigation & Audit Center</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#64748B; font-size:24px; margin-bottom:40px;'>Peta kendali preventif keterlambatan logistik dan audit performa vendor.</p>", unsafe_allow_html=True)
    
    st.markdown("<h3 style='color:#0F1F3D; font-size:28px; font-weight:800; margin-bottom:15px;'>Risk Indicators KPI</h3>", unsafe_allow_html=True)
    r_c1, r_c2, r_c3 = st.columns(3)
    r_c1.markdown(kpi_card("High Risk Supplier", f"{df[df['Risk_Level'] == 'High Risk']['Supplier_Name'].nunique()} Vendor", "#EF4444"), unsafe_allow_html=True)
    r_c2.markdown(kpi_card("Late Delivery Rate", f"{(df['Late_delivery_risk'].sum() / len(df)) * 100:.1f}%", "#EF4444"), unsafe_allow_html=True)
    r_c3.markdown(kpi_card("Average Delay Gap", f"{df['Delivery_Gap'].mean():.2f} Days", "#EF4444"), unsafe_allow_html=True)
    
    st.markdown("<br><hr><br>", unsafe_allow_html=True)

    def set_plotly_layout_risk(fig, title):
        fig.update_layout(
            title=dict(text=f"<b>{title}</b>", font=dict(size=26, color='black')),
            paper_bgcolor='white', plot_bgcolor='white', font=dict(color='black', size=16),
            margin=dict(l=30, r=30, t=80, b=30), height=550,
            shapes=[dict(type="rect", xref="paper", yref="paper", x0=0, y0=0, x1=1, y1=1, line=dict(color="#CBD5E1", width=2))]
        )
        fig.update_xaxes(showline=True, linewidth=1, linecolor='black', gridcolor='#E2E8F0', title_font=dict(size=20, color='black'), tickfont=dict(color='black', size=16))
        fig.update_yaxes(showline=True, linewidth=1, linecolor='black', gridcolor='#E2E8F0', title_font=dict(size=20, color='black'), tickfont=dict(color='black', size=16))
        return fig

    r_ch1, r_ch2 = st.columns(2)
    with r_ch1:
        risk_rank = df.groupby('Supplier_Name')['Late_delivery_risk'].mean().reset_index().sort_values('Late_delivery_risk')
        risk_rank['Late_Rate_%'] = risk_rank['Late_delivery_risk'] * 100
        fig_r1 = px.bar(risk_rank.tail(10), x='Late_Rate_%', y='Supplier_Name', orientation='h', color_discrete_sequence=['#EF4444'])
        st.plotly_chart(set_plotly_layout_risk(fig_r1, "Top 10 Supplier Risk Ranking"), use_container_width=True)
        
    with r_ch2:
        matrix = pd.crosstab(df['Department Name'], df['Risk_Level'], normalize='index').reset_index()
        heat_df = pd.melt(matrix, id_vars=['Department Name'], value_vars=['Low Risk', 'High Risk'], var_name='Risk', value_name='Prop')
        heat_df['Percentage (%)'] = heat_df['Prop'] * 100
        fig_r2 = px.density_heatmap(heat_df, x='Risk', y='Department Name', z='Percentage (%)', text_auto='.1f', color_continuous_scale='Blues')
        st.plotly_chart(set_plotly_layout_risk(fig_r2, "Risk Distribution by Department (%)"), use_container_width=True)

    supp_audit = df.groupby('Supplier_Name').agg(Avg_Gap=('Delivery_Gap','mean'), Avg_Rating=('Implicit_Rating','mean'), Tx_Count=('Order Id','count'), Risk_Level=('Risk_Level', lambda x: pd.Series.mode(x)[0])).reset_index()
    fig_r3 = px.scatter(supp_audit, x='Avg_Gap', y='Avg_Rating', color='Risk_Level', size='Tx_Count', hover_name='Supplier_Name', color_discrete_map={'Low Risk': '#38BDF8', 'Medium Risk': '#0284C7', 'High Risk': '#0F1F3D'})
    fig_r3 = set_plotly_layout_risk(fig_r3, "Reliability Matrix (Time vs Rating)")
    fig_r3.add_hline(y=3.0, line_dash="dot", line_color="#EF4444", annotation_text="Batas Bahaya Rating", annotation_font_size=18)
    fig_r3.add_vline(x=0.0, line_dash="dot", line_color="#EF4444", annotation_text="Batas SLA Keterlambatan", annotation_font_size=18)
    fig_r3.update_layout(height=700)
    st.plotly_chart(fig_r3, use_container_width=True)