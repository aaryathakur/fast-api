

from sqlalchemy.orm import declarative_base


Base = declarative_base()
class Product(BaseModel):
    id: int
    name: str
    price: float
    description: str
    quantity: int