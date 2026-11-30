from typing import List, Optional
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    address: Address


address = Address(
    street="123 something",
    city="Jaiput",
    postal_code="100001"
)

user = User(
    id=1,
    name="Pratham",
    address=address
)

user_data = {
    "id": 1,
    "name": "Hitesh",
    "address": {
        "street": "321 something",
        "city": "Paris",
        "postal_code": "20020"
    }
}

user = User(**user_data)
print(user)