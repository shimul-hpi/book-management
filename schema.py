from pydantic import BaseModel
from typing import Optional
class BookCreate(BaseModel):  
    name : str

class BookUpdate(BaseModel):
    name : Optional[str] = None


class BookResponse(BookCreate):
    id : int

    class Config:
        from_attributes = True
