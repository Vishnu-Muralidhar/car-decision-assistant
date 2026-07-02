import uuid
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.repositories.car_repository import CarRepository
from app.schemas.car_schemas import CarResponse, CarListResponse, ErrorResponse

router = APIRouter(prefix="/api/cars", tags=["cars"])

@router.get(
    "",
    response_model=CarListResponse,
    status_code=status.HTTP_200_OK,
    summary="Get paginated list of cars"
)
async def get_cars(
    page: int = Query(default=1, ge=1, description="Page number"),
    limit: int = Query(default=10, ge=1, le=100, description="Items per page"),
    sort: Optional[str] = Query(default=None, description="Field to sort by (e.g. 'price' or '-price')"),
    make: Optional[str] = Query(default=None, description="Filter by make"),
    model: Optional[str] = Query(default=None, description="Filter by model"),
    fuel_type: Optional[str] = Query(default=None, description="Filter by fuel type"),
    body_type: Optional[str] = Query(default=None, description="Filter by body type"),
    transmission: Optional[str] = Query(default=None, description="Filter by transmission"),
    db: AsyncSession = Depends(get_db)
):
    """
    Returns a paginated list of cars matching the provided criteria.
    """
    repo = CarRepository(db)
    items = await repo.get_cars_paginated(
        page=page,
        limit=limit,
        sort=sort,
        make=make,
        model=model,
        fuel_type=fuel_type,
        body_type=body_type,
        transmission=transmission
    )
    total = await repo.count_cars(
        make=make,
        model=model,
        fuel_type=fuel_type,
        body_type=body_type,
        transmission=transmission
    )

    return CarListResponse(
        items=items,
        total=total,
        page=page,
        limit=limit
    )

@router.get(
    "/{id}",
    response_model=CarResponse,
    status_code=status.HTTP_200_OK,
    responses={status.HTTP_404_NOT_FOUND: {"model": ErrorResponse}},
    summary="Get detailed specifications of a car"
)
async def get_car_by_id(
    id: uuid.UUID,
    db: AsyncSession = Depends(get_db)
):
    """
    Returns the detailed properties of a single car by its UUID.
    Raises 404 if the car cannot be found.
    """
    repo = CarRepository(db)
    car = await repo.get_by_id(id)
    if not car:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Car with ID {id} not found"
        )
    return car
