from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..schemas import InterpretRequest, LLMResponse, Answer, Source, IntentConstraint
from ..services import llm_processor
import uuid

router = APIRouter()

@router.post("/interpret", response_model=LLMResponse)
async def interpret_user_question(request: InterpretRequest, db: AsyncSession = Depends(get_db)):
    """
    Interpret user question
    """
    # Process the question using LLM
    answer_text = await llm_processor.generate_answer(request.airport, request.text)
    
    # Create response
    response = LLMResponse(
        answer=Answer(
            text=answer_text,
            sources=[
                Source(
                    type="api",
                    provider="FlightAPI.io",
                    endpoint="/airport-schedule",
                    params={"airport": request.airport}
                )
            ]
        ),
        reasoning=IntentConstraint(
            intent="flight_information",
            constraints={"airport": request.airport}
        )
    )
    
    return response