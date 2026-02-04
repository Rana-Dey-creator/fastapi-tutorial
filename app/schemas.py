from pydantic import BaseModel
from fastapi_users import schemas
import uuid

class PostCreate(BaseModel):
    title: str
    content: str

class PostResponse(BaseModel):
    title: str
    content: str

class UserRead(schemas.BaseUser[uuid.UUID])
    pass

class UserCreate(schemas.BaseUser[uuid.Create])
    pass

class UserUpdate(schemas.BaseUser[uuid.Update])
    pass
    