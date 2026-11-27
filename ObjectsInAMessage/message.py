from pydantic import BaseModel

class Order(BaseModel):
    article: str
    amount: int