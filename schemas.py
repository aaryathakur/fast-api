from pydantic import BaseModel

#This is for Pydantic.

class Product(BaseModel):
    id: int
    name: str
    price: float
    description: str
    quantity: int

    class Config:
        # Renamed from orm_mode = True
        from_attributes = True