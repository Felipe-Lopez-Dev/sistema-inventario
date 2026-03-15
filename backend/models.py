from sqlalchemy import Column, Integer, String, Float, ForeignKey

from .database import Base


class Product(Base):
    __tablename__ = "products"

    product_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    supplier_id = Column(Integer, ForeignKey("suppliers.supplier_id"))
    category = Column(String)
    price = Column(Float)
    stock = Column(Integer, default=0)
    margen_pct = Column(Float)

    


class Supplier(Base):
    __tablename__ = "suppliers"

    supplier_id = Column(Integer, primary_key=True, index=True)
    razon_social = Column(String)
    category = Column(String)
    rut = Column(String)  # IN / OUT
    region = Column(String)
    comuna = Column(String)


    

