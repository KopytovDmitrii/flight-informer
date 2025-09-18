import os
import httpx
from openai import OpenAI
import asyncio
import aio_pika

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY", "your-api-key-here"))

async def generate_answer(airport: str, question: str) -> str:
    """
    Generate an answer using LLM based on the question and airport
    """
    # In a real implementation, you would:
    # 1. Call the schedule service to get relevant flight data
    # 2. Use that data to generate a context-aware response
    
    # For simulation, we'll create a simple response
    prompt = f"""
    You are a flight information assistant. A user has asked a question about flights at {airport} airport.
    Question: {question}
    
    Provide a helpful and concise response about flight information for this airport.
    """
    
    try:
        # Using synchronous OpenAI call for simplicity
        # In production, you might want to use async alternatives
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful flight information assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=200,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        # Fallback response if LLM fails
        return f"I can help you with flight information for {airport}. {question}"