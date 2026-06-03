import email
from http import client

from fastapi import APIRouter, Depends
from pydantic.mypy import FIELD_FULLNAME
from sqlalchemy.orm import Session
from database import get_db
from models import User, UserRole, Workspace, Amenity, Booking
from schemas import (
    BookingResponse,
    UserCreate,
    UserResponse,
    WorkspaceFilter,
    WorkspaceGet,
    BookingCreate,
    BookingResponse,
)
from auth import get_password_hash

router = APIRouter()


@router.post("/register", response_model=UserResponse)
async def create_account(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        fullname=user.fullname,
        email=user.email,
        hashed_password=get_password_hash(user.password),
        role=UserRole.client,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
