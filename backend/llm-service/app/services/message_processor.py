import asyncio
import aio_pika
import json
import os
import uuid
from datetime import datetime
from .llm_processor import generate_answer
import httpx

async def process_message(message: aio_pika.IncomingMessage):
    """
    Process incoming chat messages and generate LLM responses
    """
    async with message.process():
        try:
            # Parse the message
            body = message.body.decode()
            data = json.loads(body)
            
            # Extract relevant information
            chat_id = data.get("chatId")
            message_id = data.get("messageId")
            airport = data.get("airport")
            text = data.get("text")
            
            if not all([chat_id, message_id, airport, text]):
                print(f"Invalid message format: {data}")
                return
            
            # Generate answer using LLM
            answer_text = await generate_answer(airport, text)
            
            # Publish the response
            await publish_answer(chat_id, message_id, answer_text, airport)
            
        except Exception as e:
            print(f"Error processing message: {e}")

async def publish_answer(chat_id: str, message_id: str, answer: str, airport: str):
    """
    Publish the LLM answer to RabbitMQ
    """
    try:
        rabbitmq_url = os.getenv("RABBITMQ_URL", "amqp://user:password@localhost:5672/")
        connection = await aio_pika.connect_robust(rabbitmq_url)
        channel = await connection.channel()
        
        # Declare exchange
        exchange = await channel.declare_exchange('llm.responses', aio_pika.ExchangeType.DIRECT)
        
        # Create message body
        message_body = {
            "schemaVersion": 1,
            "eventId": str(uuid.uuid4()),
            "occurredAt": datetime.utcnow().isoformat() + "Z",
            "chatId": chat_id,
            "messageId": str(uuid.uuid4()),
            "replyToMessageId": message_id,
            "answer": {
                "text": answer,
                "sources": [
                    {
                        "type": "api",
                        "provider": "FlightAPI.io",
                        "endpoint": "/airport-schedule",
                        "params": {"airport": airport}
                    }
                ]
            },
            "reasoning": {
                "intent": "flight_information",
                "constraints": {"airport": airport}
            }
        }
        
        # Publish message
        await exchange.publish(
            aio_pika.Message(
                body=json.dumps(message_body).encode(),
                headers={
                    "traceparent": str(uuid.uuid4()),
                    "schemaVersion": "1"
                }
            ),
            routing_key="answer.ready"
        )
        
        await connection.close()
        
    except Exception as e:
        print(f"Error publishing answer: {e}")

async def start_consuming():
    """
    Start consuming messages from RabbitMQ
    """
    try:
        rabbitmq_url = os.getenv("RABBITMQ_URL", "amqp://user:password@localhost:5672/")
        connection = await aio_pika.connect_robust(rabbitmq_url)
        channel = await connection.channel()
        
        # Declare exchange and queue
        exchange = await channel.declare_exchange('llm.requests', aio_pika.ExchangeType.DIRECT)
        queue = await channel.declare_queue('llm-service.worker', durable=True)
        
        # Bind queue to exchange
        await queue.bind(exchange, routing_key='chat.message')
        
        # Start consuming
        await queue.consume(process_message)
        
        print("LLM service is consuming messages...")
        await asyncio.Future()  # Run forever
        
    except Exception as e:
        print(f"Error starting consumer: {e}")