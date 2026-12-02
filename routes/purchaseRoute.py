from fastapi import APIRouter
from database import SessionLocal
from schemas import purchaseSchema
from controllers import purchaseController

router = APIRouter()

@router.post("/CreatePurchase")
def create_purchase(purchase:purchaseSchema.PurchaseCreate):

    db = SessionLocal()

    try:
        print('hi')
        return purchaseController.create_purchase(db,purchase)

    finally:
        db.close()


@router.get("/getallPurchase")
def get_all_purchases():

    db = SessionLocal()

    try:
        return purchaseController.get_all_purchases(db)

    finally:
        db.close()



# @router.get("/getPurchaseById/{PurchaseID}")
# def get_purchase(PurchaseID:int):

#     db = SessionLocal()

#     try:

#         purchase = purchaseController.get_purchase(
#             db,
#             ItemId
#         )

#         if purchase is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Purchase Not Found"
#             )

#         return purchase

#     finally:
#         db.close()



# @router.put("/UpdateSupplier/{SupplierName}")
# def update_supplier(
#     SupplierName:str,
#     supplier:supplierSchema.SupplierUpdate
# ):
    

#     db = SessionLocal()

#     try:

#         result = supplierController.update_supplier(
#             db,
#             SupplierName,
#             supplier
#         )


#         if result is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Item Not Found"
#             )


#         return result


#     finally:
#         db.close()



# @router.delete("/DeleteSupplier/{SupplierName}")
# def delete_supplier(SupplierName:str):

#     db = SessionLocal()

#     try:

#         result = supplierController.delete_supplier(
#             db,
#             SupplierName
#         )


#         if result is None:
#             raise HTTPException(
#                 status_code=404,
#                 detail="Supplier Not Found"
#             )


#         return {
#             "message":"Supplier Deleted Successfully"
#         }


#     finally:
#         db.close()