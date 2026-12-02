from typing import Optional
from pydantic import BaseModel


class StockUpdate(BaseModel):

    ItemCode:str
    
    MinimumQuantity:str

    AvailableQuantity :str