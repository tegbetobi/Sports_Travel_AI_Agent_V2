from datetime import date
from typing import List

from pydantic import BaseModel, Field, field_validator, model_validator


# =========================================================
# Incoming request
# =========================================================

class TripRequest(BaseModel):
    """
    Request body for the /plan endpoint.
    """

    origin: str = Field(
        ...,
        min_length=2,
        max_length=100,
        examples=["Hannover"],
    )

    destinations: List[str] = Field(
        ...,
        min_length=1,
        max_length=5,
        examples=[["Munich", "Berlin"]],
    )

    start_date: date

    end_date: date


    @field_validator("origin")
    @classmethod
    def validate_origin(cls, value: str):

        value = value.strip()

        if not value:
            raise ValueError(
                "Origin must not be empty."
            )

        return value


    @field_validator("destinations")
    @classmethod
    def validate_destinations(
        cls,
        values: List[str],
    ):

        cleaned = []

        for destination in values:

            destination = destination.strip()

            if not destination:
                raise ValueError(
                    "Destination names must not be empty."
                )

            cleaned.append(destination)

        return cleaned


    @model_validator(mode="after")
    def validate_date_range(self):

        if self.end_date < self.start_date:

            raise ValueError(
                "end_date must be on or after start_date."
            )

        return self


# =========================================================
# Match response
# =========================================================

class MatchInfo(BaseModel):

    city: str
    date: str
    competition: str
    home_team: str
    away_team: str
    stadium: str


# =========================================================
# Transport response
# =========================================================

class TransportInfo(BaseModel):

    from_: str = Field(
        alias="from"
    )

    to: str
    mode: str
    departure_time: str
    arrival_time: str
    duration: str

    model_config = {
        "populate_by_name": True
    }


# =========================================================
# Hotel response
# =========================================================

class HotelInfo(BaseModel):

    name: str
    city: str
    distance_to_stadium: str
    price_estimate: str


# =========================================================
# Itinerary response
# =========================================================

class ItineraryItem(BaseModel):

    date: str
    plan: str


# =========================================================
# Final API response
# =========================================================

class TripPlanResponse(BaseModel):

    matches: List[MatchInfo]

    transport: List[TransportInfo]

    hotels: List[HotelInfo]

    stadium_tips: List[str]

    itinerary: List[ItineraryItem]