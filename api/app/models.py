"""Database tables. One ride has many riders (a one-to-many relationship)."""
from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Ride(Base):
    __tablename__ = "rides"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(80))
    meetup: Mapped[str] = mapped_column(String(120))
    max_riders: Mapped[int]
    riders: Mapped[list["Rider"]] = relationship(back_populates="ride")


class Rider(Base):
    __tablename__ = "riders"
    # The database itself refuses the same name twice on one ride.
    __table_args__ = (UniqueConstraint("ride_id", "name"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(40))
    ride_id: Mapped[int] = mapped_column(ForeignKey("rides.id"))
    ride: Mapped[Ride] = relationship(back_populates="riders")
