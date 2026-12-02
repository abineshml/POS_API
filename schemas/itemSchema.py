from typing import Optional
from pydantic import BaseModel


class ItemCreate(BaseModel):
    ItemCode:str
    ItemName:str
    ItemPrice:str
    MinimumQuantity:str
    ItemUnit:str  
    AvailableQuantity :str

class ItemUpdate(BaseModel):

    ItemCode:str
    ItemName:str
    ItemPrice:str
    MinimumQuantity:str
    ItemUnit:str

class ItemResponse(BaseModel):

    ItemCode:str
    ItemName:str
    ItemPrice:str
    MinimumQuantity:str
    ItemUnit:str
    
    class Config:
        from_attributes = True