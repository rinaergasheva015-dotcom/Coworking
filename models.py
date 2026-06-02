from __future__ import annotations
from enum import Enum
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import (
    String,
    Integer,
    Boolean,
    Text,
    ForeignKey,
    Column,
    Table,
    DateTime,
    Numeric,
    Enum as sqlEnum,
)
from typing import List
from datetime import datetime
from decimal import Decimal

# здесь описываются все классы/объекты/сущности в бд


# Это главный класс, от которого наследуются все таблицы
class Base(DeclarativeBase):
    pass


workspace_amenities = Table(
    "workspace_amenities",
    Base.metadata,
    Column("workspace_id", ForeignKey("workspaces.id"), primary_key=True),
    Column("amenities_id", ForeignKey("amenities.id"), primary_key=True),
)


class Workspace(Base):
    __tablename__ = "workspaces"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))  # Название места
    description: Mapped[str | None] = mapped_column(Text)  # Описание
    capacity: Mapped[int] = mapped_column(Integer, default=1)  # Вместимость (чел)
    price_per_hour: Mapped[Decimal] = mapped_column(Numeric(10, 2))  # Цена в час
    is_active: Mapped[bool] = mapped_column(
        Boolean, default=True
    )  # Доступно ли для брони

    bookings: Mapped[List["Booking"]] = relationship(
        back_populates="workspace", cascade="all, delete-orphan"
    )
    amenities: Mapped[List["Amenity"]] = relationship(
        secondary=workspace_amenities, back_populates="workspaces"
    )


# создали класс, где описаны роли
class UserRole(str, Enum):
    admin = "admin"
    client = "client"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    full_name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), index=True, unique=True)
    hashed_password: Mapped[str] = mapped_column(String(200))
    role: Mapped[UserRole] = mapped_column(sqlEnum(UserRole))  # роли написать вручную

    bookings: Mapped[List["Booking"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class Booking(Base):
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    workspace_id: Mapped[int] = mapped_column(ForeignKey("workspaces.id"))
    start: Mapped[datetime] = mapped_column(DateTime)
    end: Mapped[datetime] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(String(30))
    total_price: Mapped[Decimal] = mapped_column(Numeric(10, 2))

    user: Mapped["User"] = relationship(back_populates="bookings")
    workspace: Mapped["Workspace"] = relationship(back_populates="bookings")


class Amenity(Base):
    __tablename__ = "amenities"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    workspaces: Mapped[List["Workspace"]] = relationship(
        secondary=workspace_amenities, back_populates="amenities"
    )
