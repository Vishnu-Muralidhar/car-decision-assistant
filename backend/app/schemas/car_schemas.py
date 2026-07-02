import uuid
import datetime
from decimal import Decimal
from typing import List
from pydantic import BaseModel, ConfigDict, Field

class CarBase(BaseModel):
    """
    Base validation schema for Car entities containing common properties and constraints.
    """
    model_config = ConfigDict(from_attributes=True)

    make: str = Field(..., min_length=1, max_length=100)
    model: str = Field(..., min_length=1, max_length=100)
    variant: str = Field(..., min_length=1, max_length=100)
    body_type: str = Field(..., min_length=1, max_length=50)
    fuel_type: str = Field(..., min_length=1, max_length=50)
    transmission: str = Field(..., min_length=1, max_length=50)
    
    # Validations: Price > 0, Engine Capacity > 0, Mileage >= 0
    price: Decimal = Field(..., gt=0)
    engine_cc: int = Field(..., gt=0)
    power_bhp: Decimal = Field(..., gt=0)
    torque_nm: Decimal = Field(..., gt=0)
    mileage_kmpl: Decimal = Field(..., ge=0)
    
    # Validations: Safety Rating 0-5, Maintenance Score 1-10, Seating Capacity 2-9
    safety_rating: int = Field(..., ge=0, le=5)
    maintenance_score: int = Field(..., ge=1, le=10)
    boot_space: int = Field(..., ge=0)
    seating_capacity: int = Field(..., ge=2, le=9)
    ground_clearance: int = Field(..., ge=0)
    
    review_summary: str = Field(..., min_length=1)
    pros: str = Field(..., min_length=1)
    cons: str = Field(..., min_length=1)
    ownership_notes: str = Field(..., min_length=1)

class CarSummary(BaseModel):
    """
    Abbreviated schema returned for list responses to save bandwidth and memory.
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
    safety_rating: int
    mileage_kmpl: Decimal

class CarResponse(CarBase):
    """
    Detailed schema returned for single entity retrieval including timestamp metadata.
    """
    id: uuid.UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime

class CarListResponse(BaseModel):
    """
    Paginated wrapping schema returning items and pagination metadata.
    """
    items: List[CarSummary]
    total: int
    page: int
    limit: int

class ErrorResponse(BaseModel):
    """
    Standard schema for error payloads.
    """
    detail: str
