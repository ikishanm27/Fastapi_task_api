from app.schemas import Createtask, Updatetask
from sqlalchemy.orm import Session
from app.models import Task
from fastapi import HTTPException,status



def createtask(db:Session,task:Createtask):
    data=Task(**task.dict())
    db.add(data)
    db.commit()
    db.refresh(data)
    return data



def showtask(db:Session):
    return db.query(Task).all()



def deletetask(db:Session,task_id:int):
    task=db.query(Task).filter(Task.id==task_id).first()

    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
   
    db.delete(task)
    db.commit()
    return {"msg":"task delted successfully"}



def updatetask(db:Session,task:Updatetask, task_id:int):
    db_task=db.query(Task).filter(Task.id==task_id).first()

    if not db_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    
    for key,value in task.dict(exclude_unset=True).items():
        setattr(db_task,key,value)

    db.commit()
    db.refresh(db_task)
    return db_task