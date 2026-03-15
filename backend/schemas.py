from pydantic import BaseModel


class ProductBase(BaseModel):
    name: str
    supplier_id: int | None = None
    category: str
    price: float
    stock: int
    margen_pct: float | None = None


class ProductCreate(ProductBase):
    pass


class ProductResponse(ProductBase):
    product_id: int

    class Config:
        from_attributes = True


class SupplierBase(BaseModel):
    razon_social: str | None = None
    category: str | None = None
    rut: str | None = None
    region: str | None = None
    comuna: str


class SupplierCreate(SupplierBase):
    pass


class SupplierResponse(SupplierBase):
    supplier_id: int

    class Config:
        from_attributes = True

