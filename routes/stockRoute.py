from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import stockSchema
from controllers import  stockController

router = APIRouter()



@router.post("/UpdateStock/{ItemCode}")
def update_stock(
    ItemCode:str,
    stock:stockSchema.StockUpdate
):
    

    db = SessionLocal()

    try:
        print(stock)
        print(ItemCode)
        result = stockController.edit_item(
            db,
            ItemCode,
            stock
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Item Not Found"
            )


        return result


    finally:
        db.close()

