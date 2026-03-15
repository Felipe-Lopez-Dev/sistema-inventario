from fastapi import FastAPI
from .database import engine
from .models import Base
from .routes import products, suppliers

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory System API")

app.include_router(products.router)
app.include_router(suppliers.router)