from typing import Optional
from pydantic import BaseModel


class PurchaseCreate(BaseModel):

    ItemCode: str
    ItemName: str
    CurrentStock: str
    QuantityToOrder: str
    UnitPrice: str
    EstimateCost: int
    SupplierName: str

class PurchaseResponse(BaseModel):

    ItemCode: str
    ItemName: str
    CurrentStock: str
    QuantityToOrder: str
    UnitPrice: str
    EstimateCost: int
    SupplierName: str
    
    class Config:
        from_attributes = True