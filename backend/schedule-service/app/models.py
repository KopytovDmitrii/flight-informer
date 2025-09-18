from sqlalchemy import Column, String, DateTime, Text
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .database import Base

class ScheduleCache(Base):
    __tablename__ = "schedule_cache"
    
    airport = Column(String, primary_key=True)
    fetched_at = Column(DateTime(timezone=True), server_default=func.now())
    payload_json = Column(Text, nullable=False)
    ttl_until = Column(DateTime(timezone=True), nullable=False)
    
    def __repr__(self):
        return f"<ScheduleCache(airport='{self.airport}', fetched_at='{self.fetched_at}')>"