CREATE TABLE IF NOT EXISTS suppliers (
    supplier_id SERIAL PRIMARY KEY,
    razon_social TEXT,
    category TEXT,
    rut TEXT,
    region TEXT,
    comuna TEXT
);

CREATE TABLE IF NOT EXISTS products (
    product_id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    supplier_id INTEGER,
    category TEXT,
    price NUMERIC,
    stock INTEGER DEFAULT 0,
    margen_pct NUMERIC,
    FOREIGN KEY (supplier_id) REFERENCES suppliers(supplier_id)
);
