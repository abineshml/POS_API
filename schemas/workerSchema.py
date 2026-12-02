from typing import Optional
from pydantic import BaseModel


class WorkerCreate(BaseModel):

       name:str
       age:str
       gender:str
       qualification:str
       address:str
       contactNumber:str


class WorkerUpdate(BaseModel):

    name:str
    age:str
    gender:str
    qualification:str
    address:str
    contactNumber:str



class WorkerResponse(BaseModel):

    name:str
    age:str
    gender:str
    qualification:str
    address:str
    contactNumber:str


    class Config:
        from_attributes = True