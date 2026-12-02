from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import supplierSchema
from controllers import supplierController

router = APIRouter()

@router.post("/CreateSupplier")
def create_supplier(supplier:supplierSchema.SupplierCreate):

    db = SessionLocal()

    try:
        return supplierController.create_supplier(db,supplier)

    finally:
        db.close()


@router.get("/getallSupplier")
def get_all_suppliers():

    db = SessionLocal()

    try:
        return supplierController.get_all_suppliers(db)

    finally:
        db.close()



@router.get("/getSupplierByName/{SupplierName}")
def get_supplier(SupplierName:str):

    db = SessionLocal()

    try:

        supplier = supplierController.get_supplier(
            db,
            SupplierName
        )

        if supplier is None:
            raise HTTPException(
                status_code=404,
                detail="Supplier Not Found"
            )

        return supplier

    finally:
        db.close()



@router.put("/UpdateSupplier/{SupplierName}")
def update_supplier(
    SupplierName:str,
    supplier:supplierSchema.SupplierUpdate
):
    

    db = SessionLocal()

    try:

        result = supplierController.update_supplier(
            db,
            SupplierName,
            supplier
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Supplier Not Found"
            )


        return result


    finally:
        db.close()



@router.delete("/DeleteSupplier/{SupplierName}")
def delete_supplier(SupplierName:str):

    db = SessionLocal()

    try:

        result = supplierController.delete_supplier(
            db,
            SupplierName
        )


        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Supplier Not Found"
            )


        return {
            "message":"Supplier Deleted Successfully"
        }


    finally:
        db.close()