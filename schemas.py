from decimal import Decimal
from pydantic import BaseModel
from datetime import datetime
from models import UserRole


class WorkspaceFilter(BaseModel):
    start: datetime
    end: datetime
    capacity: int | None = None


class WorkspaceGet(BaseModel):
    workspace_id: int
    name: str
    capacity: int
    description: str
    price_per_hour: Decimal
    amenities: list[str]


class BookingCreate(BaseModel):
    workspace_id: int
    start: datetime
    end: datetime


class BookingResponse(BaseModel):
    booking_id: int
    user_id: int
    start: datetime
    end: datetime
    price: Decimal

    model_config = {
        "from_attributes": True
    }  # чтобы читал атрибуты объекта, не только словарь


class UserCreate(BaseModel):
    fullname: str
    email: str
    password: str


class UserResponse(BaseModel):
    id: int
    fullname: str
    email: str
    role: UserRole

    model_config = {"from_attributes": True}
