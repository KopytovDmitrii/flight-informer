import asyncio
from sqlalchemy.ext.asyncio import create_async_engine
import sqlalchemy as sa

async def test_aiosqlite():
    try:
        # Test aiosqlite connection
        engine = create_async_engine("sqlite+aiosqlite:///:memory:", echo=True)
        print("aiosqlite engine created successfully")
        
        # Test connection
        async with engine.connect() as conn:
            result = await conn.execute(sa.text("SELECT 1"))
            print(f"Query result: {result.scalar()}")
            
        print("aiosqlite is working correctly!")
        return True
    except Exception as e:
        print(f"Error with aiosqlite: {e}")
        return False

if __name__ == "__main__":
    asyncio.run(test_aiosqlite())