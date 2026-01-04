from fastapi import APIRouter,Depends, status
from app.schemas import Createtask,Updatetask
import app.services as services
from app.db import SessionLocal
from sqlalchemy.orm import Session

router=APIRouter(prefix="/task")

def get_db():
    db=SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.post("create",status_code=status.HTTP_201_CREATED)
def createtask(task:Createtask,db:Session=Depends(get_db)):
    return services.createtask(db,task)

@router.get("all", status_code=status.HTTP_200_OK)
def showtask(db:Session=Depends(get_db)):
    return services.showtask(db)

@router.delete("/{task_id}", status_code=status.HTTP_200_OK)
def deletetask(task_id:int ,db:Session=Depends(get_db)):
    return services.deletetask(db,task_id)

@router.patch("/{task_id}", status_code=status.HTTP_200_OK)
def updatetask(task_id:int, task: Updatetask, db :Session=Depends(get_db)):
    return services.updatetask(db, task, task_id)
 