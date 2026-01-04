from sqlalchemy import Column,Integer,String
from app.db import Base

class Task(Base):
    __tablename__=  "Tasks"
    id=Column(Integer,primary_key=True,index=True)
    task=Column(String,nullable=False)
    desc=Column(String,nullable=True)
    status=Column(String,nullable=True)

