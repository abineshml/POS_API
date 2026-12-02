from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import itemSchema
from controllers import itemController

router = APIRouter()

@router.post("/CreateItem")
def create_item(item:itemSchema.ItemCreate):

    db = SessionLocal()

    try:
        print('hi')
        return itemController.create_item(db,item)

    finally:
        db.close()

@router.get("/getallitem")
def get_all_items():

    db = SessionLocal()

    try:
        return itemController.get_all_items(db)

    finally:
        db.close()



@router.get("/getItemByName/{ItemName}")
def get_item(ItemName:str):

    db = SessionLocal()

    try:

        item = itemController.get_item(
            db,
            ItemName
        )

        if item is None:
            raise HTTPException(
                status_code=404,
                detail="Item Not Found"
            )

        return item

    finally:
        db.close()



@router.put("/UpdateItem/{ItemName}")
def update_item(
    ItemName:str,
    item:itemSchema.ItemUpdate
):
    

    db = SessionLocal()

    try:

        result = itemController.update_item(
            db,
            ItemName,
            item
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Item Not Found"
            )


        return result


    finally:
        db.close()



@router.delete("/Deleteitem/{ItemName}")
def delete_item(ItemName:str):

    db = SessionLocal()

    try:

        result = itemController.delete_item(
            db,
            ItemName
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Item Not Found"
            )


        return {
            "message":"Item Deleted Successfully"
        }


    finally:
        db.close()