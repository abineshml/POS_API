
from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, String

Base = declarative_base()


class Supplier(Base):

    __tablename__ = "supplier"

    SupplierID = Column(
        String(40),
        primary_key=True,
        nullable=False
    )

    SupplierName = Column(String(100), nullable=False)

    SupplierAddress = Column(String(200))
