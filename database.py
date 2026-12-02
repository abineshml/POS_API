from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

SERVER = r"ABI\SQLEXPRESS"
DATABASE = "UtthiraPord"

connection_string = (
    f"mssql+pyodbc://@{SERVER}/{DATABASE}"
    "?driver=ODBC+Driver+17+for+SQL+Server"
    "&trusted_connection=yes"
)

engine = create_engine(connection_string)

SessionLocal = sessionmaker(bind=engine) 