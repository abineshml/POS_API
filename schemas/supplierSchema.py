
from pydantic import BaseModel


class SupplierCreate(BaseModel):

    SupplierID: str
    SupplierName: str
    SupplierAddress: str


class SupplierUpdate(BaseModel):

    SupplierID: str
    SupplierName: str
    SupplierAddress: str


class SupplierResponse(BaseModel):

    SupplierID: str
    SupplierName: str
    SupplierAddress: str

    class Config:
        from_attributes = True
