import uuid
from typing import List, Optional
from decimal import Decimal
from pydantic import BaseModel, Field, ConfigDict

class PrioritySliders(BaseModel):
    """
    User preference weights for scoring (1 to 5 scale).
    """
    safety: int = Field(..., ge=1, le=5)
    mileage: int = Field(..., ge=1, le=5)
    maintenance: int = Field(..., ge=1, le=5)
    performance: int = Field(..., ge=1, le=5)
    features: int = Field(..., ge=1, le=5)

class RecommendationRequest(BaseModel):
    """
    Preferences payload sent to the recommendation engine.
    """
    budget: Decimal = Field(..., gt=0, description="Target budget in INR")
    fuel_type: str = Field(..., min_length=1)
    body_type: Optional[str] = Field(default=None, description="Optional body filter (SUV, Sedan, etc.)")
    transmission: Optional[str] = Field(default=None, description="Optional transmission filter (Manual, Automatic)")
    primary_usage: str = Field(..., min_length=1, description="Primary usage (Family, Daily Commute, Highway, Weekend)")
    priorities: PrioritySliders

class ScoreBreakdown(BaseModel):
    """
    Points awarded across the 6 scoring categories.
    """
    budget_match: float = Field(..., ge=0, le=20)
    safety: float = Field(..., ge=0, le=25)
    mileage: float = Field(..., ge=0, le=15)
    maintenance: float = Field(..., ge=0, le=15)
    performance: float = Field(..., ge=0, le=10)
    usage_match: float = Field(..., ge=0, le=15)

class DecisionReason(BaseModel):
    """
    Deterministic pros/cons checklist for matches and tradeoffs.
    """
    strong_matches: List[str]
    tradeoffs: List[str]

class RecommendedCarResponse(BaseModel):
    """
    Single recommended vehicle schema returned in final list.
    """
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    make: str
    model: str
    variant: str
    body_type: str
    fuel_type: str
    transmission: str
    price: Decimal
    overall_score: float = Field(..., ge=0, le=100)
    score_breakdown: ScoreBreakdown
    decision_reason: DecisionReason
    
    # Placeholder for Phase 6 LLM narrative explanations
    ai_explanation: Optional[str] = Field(
        default=None, 
        description="Personalized text narrative compiled asynchronously by Groq"
    )

class RecommendationListResponse(BaseModel):
    """
    List of recommendations matching the query.
    """
    recommendations: List[RecommendedCarResponse]

class ErrorResponse(BaseModel):
    """
    Standard error payload response contract.
    """
    detail: str
