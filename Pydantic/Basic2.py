from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id:int
    name:str
    is_active:bool=True

try:
    user =  User(id=123,name="Pranav")
    print(user)
    print(user.is_active)

except ValidationError as e:
    print(e)
