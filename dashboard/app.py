import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Inventory Dashboard", layout="wide")

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

        .stApp {
            background: radial-gradient(1200px 600px at 10% 10%, #f6f2ea 0%, #f8f6f1 40%, #f3f0ea 100%);
            color: #1f1d1a;
            font-family: "IBM Plex Sans", sans-serif;
        }
        .app-wrap {
            max-width: 1200px;
            margin: 0 auto;
            padding: 12px 8px 36px 8px;
        }
        .hero {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 24px;
            padding: 24px 28px;
            border-radius: 18px;
            background: linear-gradient(135deg, #1f1d1a 0%, #3a332b 45%, #6b5b49 100%);
            color: #f6f2ea;
            box-shadow: 0 12px 30px rgba(21, 18, 14, 0.2);
        }
        .hero h1 {
            font-family: "Playfair Display", serif;
            font-size: 32px;
            margin: 0 0 6px 0;
            letter-spacing: 0.5px;
        }
        .hero p {
            margin: 0;
            font-size: 15px;
            opacity: 0.85;
        }
        .badge {
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #f6f2ea;
            opacity: 0.75;
        }
        .kpi-card {
            background: #ffffff;
            border-radius: 16px;
            padding: 18px 20px;
            box-shadow: 0 8px 20px rgba(21, 18, 14, 0.08);
            border: 1px solid #eee7dc;
        }
        .kpi-label {
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
            color: #7b6f64;
            margin-bottom: 6px;
        }
        .kpi-value {
            font-size: 28px;
            font-weight: 600;
            color: #1f1d1a;
        }
        .section-title {
            font-family: "Playfair Display", serif;
            font-size: 22px;
            margin: 26px 0 8px 0;
        }
        .panel {
            background: #ffffff;
            border-radius: 16px;
            padding: 16px;
            border: 1px solid #eee7dc;
            box-shadow: 0 8px 20px rgba(21, 18, 14, 0.06);
        }
        .muted {
            color: #7b6f64;
            font-size: 13px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown('<div class="app-wrap">', unsafe_allow_html=True)
st.markdown(
    """
    <div class="hero">
        <div>
            <div class="badge">Sistema de Inventario</div>
            <h1>Panel Ejecutivo</h1>
            <p>Visibilidad clara de productos, stock y alertas criticas.</p>
        </div>
        <div class="muted">Actualizacion en vivo desde la API</div>
    </div>
    """,
    unsafe_allow_html=True
)

# ==========================================
# Cargar productos
# ==========================================

def load_products():
    response = requests.get(f"{API_URL}/products/")
    if response.status_code == 200:
        return pd.DataFrame(response.json())
    return pd.DataFrame()

products_df = load_products()

# ==========================================
# KPIs
# ==========================================

st.markdown('<div class="section-title">Resumen</div>', unsafe_allow_html=True)
col1, col2, col3 = st.columns(3)

total_products = len(products_df) if not products_df.empty else 0
total_stock = int(products_df["stock"].sum()) if not products_df.empty else 0
low_stock_count = len(products_df[products_df["stock"] < 10]) if not products_df.empty else 0

with col1:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Total productos</div>
            <div class="kpi-value">{total_products}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Stock total</div>
            <div class="kpi-value">{total_stock}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="kpi-card">
            <div class="kpi-label">Bajo stock</div>
            <div class="kpi-value">{low_stock_count}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# ==========================================
# Tabla Productos
# ==========================================

st.markdown('<div class="section-title">Inventario actual</div>', unsafe_allow_html=True)
st.markdown('<div class="panel">', unsafe_allow_html=True)
if not products_df.empty:
    st.dataframe(products_df, use_container_width=True, height=380)
else:
    st.info("No hay productos registrados.")
st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# Bajo Stock
# ==========================================

st.markdown('<div class="section-title">Productos bajo stock</div>', unsafe_allow_html=True)
st.markdown('<div class="panel">', unsafe_allow_html=True)
if not products_df.empty:
    low_stock_df = products_df[products_df["stock"] < 10]
    if not low_stock_df.empty:
        st.dataframe(low_stock_df, use_container_width=True, height=240)
    else:
        st.success("No hay productos con bajo stock.")
st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
# Grafico de Stock
# ==========================================

st.markdown('<div class="section-title">Distribucion de stock</div>', unsafe_allow_html=True)
st.markdown('<div class="panel">', unsafe_allow_html=True)
if not products_df.empty:
    st.bar_chart(products_df.set_index("name")["stock"])
st.markdown('</div>', unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
