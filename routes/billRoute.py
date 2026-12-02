from fastapi import APIRouter, HTTPException
from database import SessionLocal
from schemas import billSchema
from controllers import billController

router = APIRouter()

@router.post("/CreateBill")
def create_bill(bill:billSchema.BillCreate):
    print("This is from route:",bill)

    db = SessionLocal()
    try:
        return billController.create_bill(db, bill)
    finally:
        db.close()

@router.get("/GetAllBill")
def get_all_billing():

    db = SessionLocal()

    try:
        return billController.get_all_bill(db)
    finally:
        db.close()

# @router.get("/getByBillId")
# def get_billing(billId:str):

#     db = SessionLocal()

#     try:
#         billing = billingController.get_billing(
#             db,
#             billId
#         )

#         if billing is None:
#             raise HTTPException(
#                 status_code=404,
#                 details="Billing Not Found"
#             )
        
#         return billing

#     finally:
#         db.close()