"""The shape of the JSON coming in and going out. Bad input is rejected here."""
from pydantic import BaseModel, ConfigDict, Field


class RideCreate(BaseModel):
    title: str = Field(min_length=3, max_length=80)
    meetup: str = Field(min_length=3, max_length=120)
    max_riders: int = Field(ge=2, le=50)


class RiderCreate(BaseModel):
    name: str = Field(min_length=1, max_length=40)


class RiderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str


class RideOut(RideCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    riders: list[RiderOut]
