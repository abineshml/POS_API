from email import message

from sqlalchemy.orm import Session
from models.itemModels import Item

def edit_item(db: Session, ItemCode:str, item):

    db_stock = db.query(Item).filter(
        Item.ItemCode == ItemCode
    ).first()
    print("db_stock",item)
    

    if db_stock:

        db_stock.ItemCode = item.ItemCode
        db_stock.AvailableQuantity = item.AvailableQuantity
        db_stock.MinimumQuantity = item.MinimumQuantity
      

        db.commit()
        db.refresh(db_stock)


    return {'message': 'Stock updated successfully'}




  
   