from sqlalchemy import create_engine
from sqlalchemy.orm import Session,sessionmaker,declarative_base

db_url="postgresql://postgres:1234@localhost:5432/postgres"
engine=create_engine(db_url)
SessionLocal= sessionmaker(bind=engine)

Base=declarative_base()
print("its running fine")
