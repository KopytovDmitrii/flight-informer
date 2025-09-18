from sqlalchemy import Column, String, DateTime
from sqlalchemy.sql import func
import uuid
from .database import Base
from .config import settings # Import settings

# Use String for ID when using SQLite, UUID for PostgreSQL

if "sqlite" in settings.database_url.lower(): # Use settings.database_url
    IDType = String
    default_id = lambda: str(uuid.uuid4())
else:
    from sqlalchemy.dialects.postgresql import UUID
    def IDType(**kwargs): 
        return UUID(as_uuid=True, **kwargs)
    default_id = lambda: uuid.uuid4()

class User(Base):
    __tablename__ = "users"
    
    id = Column(IDType(), primary_key=True, default=default_id)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=True)
    picture = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<User(id='{self.id}', email='{self.email}')>"