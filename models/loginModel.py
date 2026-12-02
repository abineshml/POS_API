from sqlalchemy.orm import declarative_base
from sqlalchemy import Column,Integer, String



Base = declarative_base()

# class Login(Base):

#     __tablename__ = "login"

# id = (Column(Integer,primary_key=True, index=True, autoincrement=True))
# email = (Column(String(100)))
# password = (Column(String(200)))
# name = (Column(String(100)))
# roleID = (Column(Integer))


class register(Base):

    __tablename__ = "register"

    id = (Column(Integer,primary_key=True, index=True, autoincrement=True))
    email = Column(String(100))
    password = Column(String(200))
    name = Column(String(100))
    roleID = Column(Integer)