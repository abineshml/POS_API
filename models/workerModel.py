from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer,  String

Base = declarative_base()


class Worker(Base):

    __tablename__ = "worker"

    WorkerID = Column(
             Integer,
             primary_key=True,
             index=True,
             autoincrement=True
         )
     

    name = Column(String(100), nullable=False)
    age = Column(String(100))
    gender = Column(String(20))
    qualification = Column(String(100))
    address = Column(String(255))   
    contactNumber = Column(String(15))