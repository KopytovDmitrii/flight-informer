from pydantic import BaseModel
from typing import Dict, Any, List, Optional
from enum import Enum

class AirportCode(str, Enum):
    DXB = "DXB"
    LHR = "LHR"
    CDG = "CDG"
    SIN = "SIN"
    HKG = "HKG"
    AMS = "AMS"

class InterpretRequest(BaseModel):
    airport: AirportCode
    text: str

class IntentConstraint(BaseModel):
    intent: str
    constraints: Dict[str, Any]

class Source(BaseModel):
    type: str
    provider: str
    endpoint: str
    params: Dict[str, Any]

class Answer(BaseModel):
    text: str
    sources: List[Source]

class LLMResponse(BaseModel):
    answer: Answer
    reasoning: IntentConstraint