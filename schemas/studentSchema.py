from typing import Optional
from pydantic import BaseModel


class StudentCreate(BaseModel):

    StudentName: str
    Age: str
    Gender: str
    Qualification: str
    Address: str
    ContactNumber: str



class StudentUpdate(BaseModel):

    StudentName: str
    Age: int
    Gender: str
    Qualification: str
    Address: str
    ContactNumber: str



class StudentResponse(BaseModel):

    StudentID: int
    StudentName: str
    Age: int
    Gender: str
    Qualification: str
    Address: str
    ContactNumber: str


    class Config:
        from_attributes = True