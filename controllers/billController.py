from sqlalchemy.orm import Session
from sqlalchemy import text
from models.billModel import Bill, BillItem


def create_bill(db: Session, bill):

    try:

        print("This is from controller:", bill)

        db_bill = Bill(
            phoneNumber=bill.phoneNumber,
            grandTotal=bill.grandTotal
        )

        db.add(db_bill)
        db.flush()

        for item in bill.items:

            db_item = BillItem(
                billId=db_bill.billId,
                itemCode=item.itemCode,
                itemName=item.itemName,
                oneUnitPrice=item.oneUnitPrice,
                totalQuantity=item.totalQuantity,
                total=item.total
            )

            db.add(db_item)

        db.commit()
        db.refresh(db_bill)

        return {
            "billId": db_bill.billId,
            "message": "Bill created successfully"
        }

    except Exception as e:

        db.rollback()

        print("Error creating bill:", str(e))

        raise


def get_all_bill(db: Session):

    result = db.execute(
        text("EXEC GetAllBill")
    )

    return [dict(row) for row in result.mappings().all()]