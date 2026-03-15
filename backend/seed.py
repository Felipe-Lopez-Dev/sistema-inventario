import random

from .database import SessionLocal
from .models import Product, Supplier


SUPPLIERS = [
    {"razon_social": "Andes Supply SPA", "category": "Insumos", "rut": "76.543.210-1", "region": "Metropolitana", "comuna": "Santiago"},
    {"razon_social": "Norte Industrial Ltda", "category": "Equipos", "rut": "79.123.456-7", "region": "Antofagasta", "comuna": "Antofagasta"},
    {"razon_social": "Pacific Trading", "category": "Electronica", "rut": "77.987.654-3", "region": "Valparaiso", "comuna": "Valparaiso"},
    {"razon_social": "Sur Logistica", "category": "Bodega", "rut": "75.555.888-2", "region": "Biobio", "comuna": "Concepcion"},
]


PRODUCTS = [
    {"name": "Terminal POS A1", "category": "Electronica"},
    {"name": "Scanner QR Z5", "category": "Electronica"},
    {"name": "Caja Contadora C20", "category": "Equipos"},
    {"name": "Balanza Pro 15kg", "category": "Equipos"},
    {"name": "Pack Etiquetas 1000u", "category": "Insumos"},
    {"name": "Rollo Termico 80mm", "category": "Insumos"},
    {"name": "Estanteria Modular", "category": "Bodega"},
    {"name": "Pallet Reforzado", "category": "Bodega"},
]


def seed():
    db = SessionLocal()
    try:
        if db.query(Product).count() > 0:
            print("Seed omitido: ya existen productos.")
            return

        suppliers = []
        for data in SUPPLIERS:
            supplier = Supplier(**data)
            db.add(supplier)
            suppliers.append(supplier)

        db.commit()
        for supplier in suppliers:
            db.refresh(supplier)

        for item in PRODUCTS:
            supplier = random.choice(suppliers)
            price = round(random.uniform(8, 250), 2)
            stock = random.randint(5, 120)
            margen = round(random.uniform(8, 35), 2)
            product = Product(
                name=item["name"],
                supplier_id=supplier.supplier_id,
                category=item["category"],
                price=price,
                stock=stock,
                margen_pct=margen
            )
            db.add(product)

        db.commit()
        print("Seed completado: productos y proveedores creados.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
