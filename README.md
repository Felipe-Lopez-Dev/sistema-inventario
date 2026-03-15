# Sistema de Inventario

Proyecto full-stack ligero para gestionar productos y proveedores con una API en FastAPI, un dashboard en Streamlit y un reporte PDF.

**Stack**
- Backend: FastAPI + SQLAlchemy + PostgreSQL
- Dashboard: Streamlit
- Reportes: Pandas + Matplotlib + FPDF (diseño ejecutivo)

## Estructura
- `backend/`: API y modelos
- `dashboard/`: Streamlit, vista rapida HTML y generador de PDF
- `database/`: scripts de base de datos
- `outputs/`: archivos generados (graficos y PDF)

## Requisitos
Instala dependencias desde `requirements.txt`.

```bash
pip install -r requirements.txt
```

## Ejecutar API
Desde la raiz del proyecto:

```bash
uvicorn backend.main:app --reload
```

Opcionalmente puedes definir `DATABASE_URL`:

```powershell
$env:DATABASE_URL="postgresql://postgres:planetacometa@localhost:5432/inventory_db"
```

```bash
export DATABASE_URL="postgresql://postgres:planetacometa@localhost:5432/inventory_db"
```

La API crea las tablas automaticamente en la base configurada por `DATABASE_URL`.

## Endpoints
- `GET /products/` lista productos
- `POST /products/` crea producto
- `GET /suppliers/` lista proveedores
- `POST /suppliers/` crea proveedor

Ejemplo de body para crear producto:

```json
{
  "name": "Producto A",
  "supplier_id": 1,
  "category": "Categoria",
  "price": 12.5,
  "stock": 50,
  "margen_pct": 18
}
```

Ejemplo de body para crear proveedor:

```json
{
  "razon_social": "Proveedor SPA",
  "category": "Insumos",
  "rut": "12.345.678-9",
  "region": "Metropolitana",
  "comuna": "Santiago"
}
```

## Ejecutar Dashboard (Streamlit)
En otra terminal:

```bash
streamlit run dashboard/app.py
```

## Generar PDF de KPIs
```bash
python dashboard/dashboard.py
```

El PDF y los graficos se guardan en `outputs/`.
Los graficos se ubican en la primera pagina en dos columnas.

## Datos de ejemplo (seed)
Para cargar datos sinteticos en la base:

```bash
python -m backend.seed
```

## Notas
- La base de datos es PostgreSQL. Cambia `DATABASE_URL` en el entorno si necesitas otro host/usuario.
