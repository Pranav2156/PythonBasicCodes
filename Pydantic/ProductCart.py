from pydantic import BaseModel,EmailStr,Field

# class Product(BaseModel):
#     title:str = Field(min_length=3,max_length=50)
#     price :float = Field(gt = 0,description="Must be Greater than 0")
#     contact_email : EmailStr
#
# item = Product(title="Laptop",price=99.56,contact_email="abc@gamil.com")
#
#print(item)


class teacher(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    salary: float = Field(gt=0, lt=90000)
    email: EmailStr

t1 = teacher(name="aohak", salary=6843.63, email="eaif@bua.com")

print(t1)
