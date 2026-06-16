from pydantic import BaseModel
from datetime import datetime
from typing import Optional, Dict, Any

class TaskBase(BaseModel):
    title: str
    description: str

class TaskCreate(TaskBase):
    pass

class TaskResponse(TaskBase):
    id: int
    status: str
    result: Optional[Dict[str, Any]] = None
    logs: Optional[Dict[str, Any]] = None
    created_at: datetime
    updated_at: Optional[datetime] = None
    owner_id: int

    class Config:
        from_attributes = True

class TaskStatusUpdate(BaseModel):
    status: str
    result: Optional[Dict[str, Any]] = None
    logs: Optional[Dict[str, Any]] = None
