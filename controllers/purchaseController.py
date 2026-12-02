from sqlalchemy.orm import Session
from models.purchaseModel import Purchase

def create_purchase(db: Session, purchase):
    print(purchase)
    db_purchase = Purchase(
        ItemCode=purchase.ItemCode,
        ItemName = purchase.ItemName,
        CurrentStock = purchase.CurrentStock,
        QuantityToOrder = purchase.QuantityToOrder,
        UnitPrice = purchase.UnitPrice,
        EstimateCost = purchase.EstimateCost,
        Supplier = purchase.SupplierName
    )   
    print(db_purchase)

    db.add(db_purchase)
    db.commit()

    return {'message': 'Purchase created successfully'}

def get_all_purchases(db: Session):

    return db.query(Purchase).all()



def get_purchase(db: Session, ItemName:str):

    return db.query(Purchase).filter(
        Purchase.ItemName == ItemName
    ).first()