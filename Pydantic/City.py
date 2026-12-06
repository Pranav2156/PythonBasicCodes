from pydantic import BaseModel


class Address(BaseModel):
    city:str
    zip_code:str

class Customer(BaseModel):
    name:str
    adddress:Address

data ={
    "name" : "Charlie",
    "adddress" : {
        "city":"Mumbai",
        "zip_code":"400703"
    }
}
customer = Customer(**data)
print(customer.adddress.city)
