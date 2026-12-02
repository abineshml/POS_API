from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String

Base = declarative_base()

class Purchase(Base):

    __tablename__ = "purchase"

    ItemID = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )
    ItemCode = Column(String(60))
    ItemName = Column(String(60))
    CurrentStock = Column(String(10))
    QuantityToOrder = Column(String(10))
    UnitPrice = Column(String(10))
    EstimateCost = Column(Integer)
    Supplier = Column(String(100))