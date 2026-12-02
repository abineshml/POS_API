from typing import Optional, List
from pydantic import BaseModel
from decimal import Decimal

class BillItemCreate(BaseModel):
    itemCode: Optional[str] = None
    itemName: Optional[str] = None
    oneUnitPrice:int
    totalQuantity:int
    total:int

class BillCreate(BaseModel):
    phoneNumber: str
    items: List[BillItemCreate]
    grandTotal: int

class BillItemResponse(BaseModel):
    id: int
    billId: int
    itemCode: Optional[str] = None
    itemName: Optional[str] = None
    oneUnitPrice: int
    totalQuantity: int
    total: int

    class config:
        from_attributes = True

class BillResponse(BaseModel):
    billId: int
    phoneNumber: Optional[str] = None
    billDate: Optional[str] = None
    grandTotal: int
    items: List[BillItemResponse] = []

    class config:
        from_attributes = True