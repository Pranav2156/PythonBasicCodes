from typing import Optional

from pydantic import BaseModel,EmailStr


class User(BaseModel):
    age:int
    email:EmailStr
    is_active:bool = True
    nickname:Optional[str] = None

user_data = {
    "age":"25",
    "email":"abc@gamil.com",
    "is_active":"true"
}

user = User(**user_data)
print(user.age)
print(user.email)
print(user.model_dump())
