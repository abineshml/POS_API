
from sqlalchemy.orm import Session
from models.supplierModel import Supplier

def create_supplier(db: Session, supplier):
    print(supplier)

    db_supplier = Supplier(
        SupplierID=supplier.SupplierID,
        SupplierName=supplier.SupplierName,
        SupplierAddress=supplier.SupplierAddress
    )

    db.add(db_supplier)
    db.commit()
    db.refresh(db_supplier)

    return {'message': 'Supplier created successfully'}


def get_all_suppliers(db: Session):

    return db.query(Supplier).all()


def get_supplier(db: Session, SupplierName: str):

    return db.query(Supplier).filter(
        Supplier.SupplierName == SupplierName
    ).first()


def update_supplier(db: Session, SupplierName: str, supplier):

    db_supplier = db.query(Supplier).filter(
        Supplier.SupplierName == SupplierName
    ).first()

    if db_supplier is None:
        return None

    db_supplier.SupplierID = supplier.SupplierID
    db_supplier.SupplierName = supplier.SupplierName
    db_supplier.SupplierAddress = supplier.SupplierAddress

    db.commit()
    db.refresh(db_supplier)

    return {'message': 'Supplier updated successfully'}


def delete_supplier(db: Session, SupplierName: str):

    db_supplier = db.query(Supplier).filter(
        Supplier.SupplierName == SupplierName
    ).first()

    if db_supplier is None:
        return None

    db.delete(db_supplier)
    db.commit()

    return {'message': 'Supplier deleted successfully'}
