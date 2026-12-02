from email import message

from sqlalchemy.orm import Session
from models.itemModels import Item


def create_item(db: Session, item):
    print(item)
    db_item = Item(
        ItemCode=item.ItemCode,
        ItemName = item.ItemName,
        ItemPrice = item.ItemPrice,
        MinimumQuantity = item.MinimumQuantity,
        ItemUnit = item.ItemUnit,
        AvailableQuantity = item.AvailableQuantity
    )   
    # print(db_item)

    db.add(db_item)
    db.commit()

    return {'message':"Item created successfully"}



def get_all_items(db: Session):

    return db.query(Item).all()



def get_item(db: Session, ItemName:str):

    return db.query(Item).filter(
        Item.ItemName == ItemName
    ).first()




def update_item(db: Session, ItemName:str, item):

    db_item = db.query(Item).filter(
        Item.ItemName == ItemName
    ).first()
    print("db_item",db_item)
    

    if db_item:

        db_item.ItemCode = item.ItemCode
        db_item.ItemName = item.ItemName
        db_item.ItemPrice = item.ItemPrice
        db_item.MinimumQuantity = item.MinimumQuantity
        db_item.ItemUnit = item.ItemUnit

        db.commit()
        db.refresh(db_item)


    return {'message': 'Item updated successfully'}



def delete_item(db:Session, ItemName:str):
  
    db_item= db.query(Item).filter(
        Item.ItemName == ItemName
    ).first()
 


    if db_item:

        db.delete(db_item)
        db.commit()


    return {'message': 'Item deleted successfully'}