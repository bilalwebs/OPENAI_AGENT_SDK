from pydantic import BaseModel
from dataclasses import dataclass


class MathResult(BaseModel):
    n1: int
    n2: int
    operation: str
    result: float


@dataclass
class UserContext:
    name: str
    age: int
    role: str


class MyDataOutput(BaseModel):
    is_hotel_sannata_query: bool
    is_hotel_sannata_account_or_tax: bool
    reason: str