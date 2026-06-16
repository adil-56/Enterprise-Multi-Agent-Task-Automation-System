from pydantic import BaseModel
from datetime import datetime

class DocumentBase(BaseModel):
    filename: str
    content_type: str

class DocumentResponse(DocumentBase):
    id: int
    uploaded_at: datetime
    owner_id: int

    class Config:
        from_attributes = True
