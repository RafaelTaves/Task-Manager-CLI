from pydantic import BaseModel
from datetime import datetime
from enum import Enum
from typing import List

class TaskStatus(str, Enum):
    TODO = 'todo'
    IN_PROGRESS = 'in-progress'
    DONE = 'done'
    
class Task(BaseModel):
    id: int
    description: str
    status: TaskStatus
    createdAt: datetime
    updatedAt: datetime
    
class TaskList(BaseModel):
    tasks: List[Task]