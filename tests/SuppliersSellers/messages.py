from enum import StrEnum
from typing import Optional

from pydantic import BaseModel, Field

class Article(StrEnum):
    PENCIL = 'pencil'
    NOTEBOOK = 'notebook'
    BOOK = 'book'

class Delivery(BaseModel):
    article: Article
    amount: int = Field(gt=0)
    damaged: bool = False

class Order(BaseModel):
    seller: str
    article: Article

class OrderResponse(BaseModel):
    delivery: Optional[Delivery] = None