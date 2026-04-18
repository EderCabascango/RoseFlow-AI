from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, Float, Date
from core.database import Base

# --- SQLAlchemy Model ---
class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(Integer, primary_key=True, index=True)
    vendor_name = Column(String)
    invoice_date = Column(Date)
    rose_variety = Column(String)
    total_stems = Column(Integer)
    unit_price = Column(Float)
    tax_amount = Column(Float)
    total_amount = Column(Float)

# --- Pydantic Schema ---
class InvoiceData(BaseModel):
    """Esquema para validar la extracción de facturas de rosas en Cayambe"""
    vendor_name: str = Field(description="Nombre de la finca o proveedor de rosas")
    invoice_date: str = Field(description="Fecha de emisión de la factura (YYYY-MM-DD)")
    rose_variety: str = Field(description="Variedad de rosa (ej. Freedom, Explorer, Mondial)")
    total_stems: int = Field(description="Cantidad total de tallos de rosas")
    unit_price: float = Field(description="Precio por tallo en USD")
    tax_amount: float = Field(description="Monto de IVA o impuestos")
    total_amount: float = Field(description="Total final de la factura")

    class Config:
        from_attributes = True
