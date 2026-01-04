from pydantic import BaseModel
from typing import Optional

class Createtask(BaseModel):
    task:str
    desc:str |None=None
    status:Optional[str]="pending"
    
class Updatetask(BaseModel):
    task:Optional[str]=None
    desc:Optional[str]=None
    status:Optional[str]="pending"





