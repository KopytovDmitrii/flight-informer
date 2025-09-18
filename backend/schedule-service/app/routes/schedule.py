from fastapi import APIRouter, Query, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..database import get_db
from ..models import ScheduleCache
from ..schemas import AirportCode, CountryArrivalsResponse, CityDestinationsResponse
import redis
import json
import httpx
import os
from datetime import datetime, timedelta

router = APIRouter()

# Get Redis connection
def get_redis():
    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379")
    return redis.from_url(redis_url)

@router.get("/airports/{code}/arrivals/countries", response_model=CountryArrivalsResponse)
async def get_countries_of_arrivals(
    code: AirportCode,
    since_hours: int = Query(default=24, ge=1),
    db: AsyncSession = Depends(get_db)
):
    """
    Countries of arrivals for airport
    """
    # Check cache first
    redis_client = get_redis()
    cache_key = f"arrivals:countries:{code}:{since_hours}"
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        # Return cached data
        data = json.loads(cached_data)
        return CountryArrivalsResponse(items=data["items"])
    
    # Simulate fetching data from external API
    # In a real implementation, you would call the FlightAPI.io endpoint
    sample_data = {
        "items": [
            {"country": "Germany", "count": 12},
            {"country": "France", "count": 8},
            {"country": "UK", "count": 15},
            {"country": "USA", "count": 5}
        ]
    }
    
    # Cache the data for 15 minutes
    redis_client.setex(cache_key, 900, json.dumps(sample_data))
    
    return CountryArrivalsResponse(items=sample_data["items"])

@router.get("/airports/{code}/destinations/cities", response_model=CityDestinationsResponse)
async def get_destinations_by_city(
    code: AirportCode,
    carrier: str = Query(default=None),
    db: AsyncSession = Depends(get_db)
):
    """
    Destinations by city (carrier optional)
    """
    # Check cache first
    redis_client = get_redis()
    cache_key = f"destinations:cities:{code}"
    if carrier:
        cache_key += f":{carrier}"
    
    cached_data = redis_client.get(cache_key)
    
    if cached_data:
        # Return cached data
        data = json.loads(cached_data)
        return CityDestinationsResponse(items=data["items"])
    
    # Simulate fetching data from external API
    # In a real implementation, you would call the FlightAPI.io endpoint
    sample_data = {
        "items": [
            {"city": "Frankfurt", "country": "Germany", "flights": 5},
            {"city": "Paris", "country": "France", "flights": 3},
            {"city": "New York", "country": "USA", "flights": 7}
        ]
    }
    
    # Add carrier filter if specified
    if carrier:
        sample_data["items"] = [item for item in sample_data["items"] if carrier.lower() in item["city"].lower()]
    
    # Cache the data for 15 minutes
    redis_client.setex(cache_key, 900, json.dumps(sample_data))
    
    return CityDestinationsResponse(items=sample_data["items"])