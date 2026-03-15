# Instrucciones para agentes

## Objetivo
Mantener este repositorio simple, funcional y listo para publicarse en GitHub. Evita agregar complejidad innecesaria.

## Backend
- La base de datos por defecto es PostgreSQL via `DATABASE_URL`.
- Las tablas se crean automaticamente en el arranque de la API.
- Mantener los schemas alineados con los modelos SQLAlchemy.
- No introducir dependencias pesadas sin necesidad.
- Para datos de demo, usar `python -m backend.seed`.

## Dashboard
- Streamlit usa la API local en `http://127.0.0.1:8000`.
- El reporte PDF se genera en `outputs/`.
- El PDF usa FPDF con un estilo ejecutivo.
- Los graficos del PDF van en la primera pagina en dos columnas.

## Buenas practicas
- Mantener nombres y mensajes en ASCII para evitar problemas de encoding.
- Actualizar `requirements.txt` cuando se agreguen dependencias.
- Documentar cambios relevantes en `README.md`.
