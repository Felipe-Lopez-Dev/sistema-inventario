import os
import sys
from pathlib import Path
from datetime import datetime

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from fpdf import FPDF

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from backend.database import engine
from backend.models import Base

# Asegura que las tablas existan
Base.metadata.create_all(bind=engine)

products = pd.read_sql("SELECT * FROM products", engine)
suppliers = pd.read_sql("SELECT * FROM suppliers", engine)

# Limpiar nombres de columnas (muy importante)
products.columns = products.columns.str.strip()
suppliers.columns = suppliers.columns.str.strip()

# Crear carpeta outputs si no existe
os.makedirs("outputs", exist_ok=True)

# ==============================
# KPIs
# ==============================

def calculate_kpis(products, suppliers):
    if products.empty:
        print("Advertencia: tabla products vacia")

    products["stock"] = pd.to_numeric(products["stock"], errors="coerce")
    products["price"] = pd.to_numeric(products["price"], errors="coerce")
    products["margen_pct"] = pd.to_numeric(products["margen_pct"], errors="coerce")

    products["inventory_value"] = products["price"] * products["stock"]

    kpis = {
        "total_products": len(products),
        "total_suppliers": len(suppliers),
        "total_stock": products["stock"].sum(),
        "inventory_value": products["inventory_value"].sum(),
        "avg_margin": products["margen_pct"].mean()
    }

    return kpis

# ==============================
# GRAFICOS
# ==============================

def stock_by_category(products):
    if "category" not in products.columns:
        print("Error: no existe columna 'category'")
        return

    products["stock"] = pd.to_numeric(products["stock"], errors="coerce")

    data = products.groupby("category", dropna=False)["stock"].sum()

    if data.empty:
        print("Advertencia: no hay datos para graficar stock por categoria")
        return

    plt.figure()
    data.plot(kind="bar")
    plt.title("Stock por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Stock Total")
    plt.tight_layout()
    plt.savefig("outputs/stock_categoria.png")
    plt.close()


def inventory_value_by_category(products):
    if "category" not in products.columns:
        print("Error: no existe columna 'category'")
        return

    products["stock"] = pd.to_numeric(products["stock"], errors="coerce")
    products["price"] = pd.to_numeric(products["price"], errors="coerce")

    products["inventory_value"] = products["price"] * products["stock"]

    data = products.groupby("category", dropna=False)["inventory_value"].sum()

    if data.empty:
        print("Advertencia: no hay datos para graficar valor por categoria")
        return

    plt.figure()
    data.plot(kind="bar")
    plt.title("Valor de Inventario por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Valor Total")
    plt.tight_layout()
    plt.savefig("outputs/valor_categoria.png")
    plt.close()

# ==============================
# PDF DASHBOARD
# ==============================

class ExecutivePDF(FPDF):
    def header(self):
        self.set_fill_color(27, 24, 20)
        self.rect(0, 0, 210, 30, "F")
        self.set_text_color(246, 242, 234)
        self.set_font("Helvetica", "B", 16)
        self.set_xy(12, 9)
        self.cell(0, 7, "Dashboard Ejecutivo - Sistema de Inventario", ln=1)
        self.set_font("Helvetica", "", 10)
        self.set_text_color(214, 206, 196)
        self.set_x(12)
        self.cell(0, 5, f"Fecha: {datetime.now().strftime('%Y-%m-%d')}", ln=1)
        self.set_draw_color(89, 76, 62)
        self.line(12, 30, 198, 30)
        self.ln(2)

    def footer(self):
        self.set_y(-14)
        self.set_text_color(122, 112, 102)
        self.set_font("Helvetica", "I", 9)
        self.cell(0, 8, "Sistema de Inventario - Reporte PDF", align="C")

    def section_title(self, text):
        self.set_text_color(27, 24, 20)
        self.set_font("Helvetica", "B", 12)
        self.cell(0, 8, text.upper(), ln=1)

    def kpi_card(self, label, value, x, y, w=62, h=26):
        self.set_xy(x, y)
        self.set_fill_color(252, 251, 249)
        self.set_draw_color(227, 217, 205)
        self.set_line_width(0.4)
        self.rect(x, y, w, h, "DF")
        self.set_xy(x + 4, y + 5)
        self.set_text_color(122, 112, 102)
        self.set_font("Helvetica", "", 9)
        self.cell(w - 8, 5, label.upper(), ln=1)
        self.set_x(x + 4)
        self.set_text_color(27, 24, 20)
        self.set_font("Helvetica", "B", 14)
        self.cell(w - 8, 8, value, ln=1)

    def panel_box(self, x, y, w, h):
        self.set_xy(x, y)
        self.set_fill_color(255, 255, 255)
        self.set_draw_color(231, 223, 212)
        self.set_line_width(0.4)
        self.rect(x, y, w, h, "DF")


def generate_pdf(kpis):
    pdf = ExecutivePDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=True, margin=12)
    pdf.add_page()

    # Resumen
    pdf.section_title("Resumen")
    pdf.kpi_card("Total productos", f"{kpis['total_products']}", 12, 38)
    pdf.kpi_card("Total suppliers", f"{kpis['total_suppliers']}", 76, 38)
    pdf.kpi_card("Stock total", f"{int(kpis['total_stock']):,}", 140, 38)
    pdf.kpi_card("Valor inventario", f"${kpis['inventory_value']:,.0f}", 12, 68)
    avg_margin = kpis["avg_margin"] if pd.notna(kpis["avg_margin"]) else 0
    pdf.kpi_card("Margen promedio", f"{avg_margin:.2f}%", 76, 68)

    # Panel de productos destacados
    pdf.set_y(98)
    pdf.section_title("Top productos por stock")
    top_products = products.sort_values("stock", ascending=False).head(4)
    panel_y = 106
    panel_h = 44
    pdf.panel_box(7, panel_y, 191, panel_h)
    pdf.set_xy(16, panel_y + 4)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(27, 24, 20)
    pdf.cell(90, 6, "Producto")
    pdf.cell(30, 6, "Stock", align="R")
    pdf.cell(50, 6, "Categoria", align="R")
    pdf.ln(7)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(82, 74, 66)
    for _, row in top_products.iterrows():
        name = str(row.get("name", ""))[:30]
        category = str(row.get("category", ""))[:18]
        stock = int(row.get("stock", 0))
        pdf.cell(80, 6, name)
        pdf.cell(47, 6, f"{stock}", align="R")
        pdf.cell(52, 6, category, align="R")
        pdf.ln(6)

    # Graficos (primera pagina, dos columnas, proporciones originales)
    charts_top = panel_y + panel_h + 6
    available_h = 297 - 12 - charts_top  # A4 height minus bottom margin
    half_h = (available_h - 6) / 2  # small gap between charts
    left_x = 12
    right_margin = 12
    max_w = 90

    def fit_image(path, max_w_mm, max_h_mm):
        img = mpimg.imread(path)
        if img is None:
            return None
        h_px, w_px = img.shape[:2]
        aspect = h_px / w_px
        w_mm = min(max_w_mm, max_h_mm / aspect)
        h_mm = w_mm * aspect
        return w_mm, h_mm

    if os.path.exists("outputs/stock_categoria.png"):
        size = fit_image("outputs/stock_categoria.png", max_w, half_h)
        if size:
            w_mm, h_mm = size
            pdf.image("outputs/stock_categoria.png", x=left_x, y=charts_top+20, w=w_mm, h=h_mm)

    if os.path.exists("outputs/valor_categoria.png"):
        size = fit_image("outputs/valor_categoria.png", max_w, half_h)
        if size:
            w_mm, h_mm = size
            right_x = 210 - right_margin - w_mm
            pdf.image(
                "outputs/valor_categoria.png",
                x=right_x,
                y=charts_top+20,
                w=w_mm,
                h=h_mm
            )

    pdf.output("outputs/dashboard.pdf")

# ==============================
# MAIN
# ==============================

def run_dashboard():
    print("Productos:", len(products))
    print("Suppliers:", len(suppliers))

    kpis = calculate_kpis(products, suppliers)

    stock_by_category(products)
    inventory_value_by_category(products)

    generate_pdf(kpis)

    print("Dashboard generado correctamente")

run_dashboard()
