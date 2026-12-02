from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String

Base = declarative_base()

class Stock(Base):

    __tablename__ = "item"

    ItemID = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    ItemCode = Column(String(20), nullable=False)
    ItemName = Column(String(40))
    ItemPrice = Column(String(10))
    MinimumQuantity = Column(String(50))
    ItemUnit = Column(String(50))
    AvailableQuantity = Column(String(50))