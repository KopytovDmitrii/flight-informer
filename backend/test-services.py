import asyncio
import os
import sys

# Add the service directories to the path
sys.path.append(os.path.join(os.getcwd(), "auth-service", "app"))
sys.path.append(os.path.join(os.getcwd(), "chat-service", "app"))
sys.path.append(os.path.join(os.getcwd(), "schedule-service", "app"))
sys.path.append(os.getcwd())

async def test_service_db(service_name, db_module):
    try:
        print(f"Testing {service_name} database connection...")
        # Test the database connection
        engine = db_module.engine
        async with engine.connect() as conn:
            result = await conn.execute(sa.text("SELECT 1"))
            print(f"{service_name} database connection successful: {result.scalar()}")
        return True
    except Exception as e:
        print(f"Error testing {service_name} database: {e}")
        return False

async def main():
    print("Testing all backend services database connections...")
    
    # Import database modules
    try:
        import sqlalchemy as sa
        from auth_service.app import database as auth_db
        from chat_service.app import database as chat_db
        from schedule_service.app import database as schedule_db
        from llm_service.app import database as llm_db
        
        results = []
        results.append(await test_service_db("Auth Service", auth_db))
        results.append(await test_service_db("Chat Service", chat_db))
        results.append(await test_service_db("Schedule Service", schedule_db))
        results.append(await test_service_db("LLM Service", llm_db))
        
        if all(results):
            print("\nAll services database connections are working!")
        else:
            print("\nSome services have database connection issues.")
            
    except ImportError as e:
        print(f"Import error: {e}")
        print("Make sure all dependencies are installed correctly.")

if __name__ == "__main__":
    asyncio.run(main())