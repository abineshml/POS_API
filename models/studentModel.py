from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String

Base = declarative_base()


class Student(Base):

    __tablename__ = "student"

    StudentID = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    StudentName = Column(String(100), nullable=False)
    Age = Column(String(100))
    Gender = Column(String(20))
    Qualification = Column(String(100))
    Address = Column(String(255))
    ContactNumber = Column(String(15))