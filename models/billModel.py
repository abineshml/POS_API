from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer,String,DateTime,text,ForeignKey,Numeric

Base = declarative_base()

class Bill(Base):

    __tablename__="bill"

    billId = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    phoneNumber = Column(String(100))

    billDate = Column(
        DateTime,
        server_default=text("GETDATE()")
    )
    grandTotal = Column(
        Integer,
    )

class BillItem(Base):
    __tablename__ = "billItem"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    billId = Column(
        Integer,
        ForeignKey("bill.billId"),
        nullable=False
    )

    itemCode = Column(String(100))
    itemName = Column(String(100))
    
    oneUnitPrice = Column(
        Integer,
        nullable=False
    )

    totalQuantity = Column(
        Integer,
        nullable=False
    )
    total = Column(
        Integer,
        nullable=False
    )

