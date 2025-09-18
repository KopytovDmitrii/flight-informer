from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

class AirportCode(str, Enum):
    DXB = "DXB"
    LHR = "LHR"
    CDG = "CDG"
    SIN = "SIN"
    HKG = "HKG"
    AMS = "AMS"

class CountryArrival(BaseModel):
    country: str
    count: int

class CountryArrivalsResponse(BaseModel):
    items: List[CountryArrival]

class CityDestination(BaseModel):
    city: str
    country: str
    flights: int

class CityDestinationsResponse(BaseModel):
    items: List[CityDestination]