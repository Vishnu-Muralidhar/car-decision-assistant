from typing import List, Optional
from decimal import Decimal
import uuid
from sqlalchemy import select, func, desc, asc
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.car import Car

class CarRepository:
    """
    Repository layer encapsulating all database operations for Car records.
    Decouples raw SQLAlchemy transactions from API/Service endpoints.
    """
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_by_id(self, car_id: uuid.UUID) -> Optional[Car]:
        """
        Fetch a single car record by its UUID.
        """
        stmt = select(Car).where(Car.id == car_id)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def get_cars_paginated(
        self,
        *,
        page: int = 1,
        limit: int = 10,
        sort: Optional[str] = None,
        make: Optional[str] = None,
        model: Optional[str] = None,
        fuel_type: Optional[str] = None,
        body_type: Optional[str] = None,
        transmission: Optional[str] = None,
    ) -> List[Car]:
        """
        Queries and returns a filtered, sorted, and paginated list of vehicles.
        """
        offset = (page - 1) * limit
        stmt = select(Car)

        # Apply filtering filters dynamically
        if make:
            stmt = stmt.where(Car.make.ilike(f"%{make}%"))
        if model:
            stmt = stmt.where(Car.model.ilike(f"%{model}%"))
        if fuel_type:
            stmt = stmt.where(Car.fuel_type.ilike(fuel_type))
        if body_type:
            stmt = stmt.where(Car.body_type.ilike(body_type))
        if transmission:
            stmt = stmt.where(Car.transmission.ilike(transmission))

        # Dynamic Sorting (supports prefix minus '-' for descending)
        if sort:
            is_desc = sort.startswith("-")
            field_name = sort[1:] if is_desc else sort
            
            # Map standard fields dynamically from model definition
            field = getattr(Car, field_name, None)
            if field:
                stmt = stmt.order_by(desc(field) if is_desc else asc(field))
            else:
                # Default order fallback if invalid attribute is provided
                stmt = stmt.order_by(desc(Car.created_at))
        else:
            stmt = stmt.order_by(desc(Car.created_at))

        # Apply pagination constraints
        stmt = stmt.offset(offset).limit(limit)
        result = await self.db.execute(stmt)
        return list(result.scalars().all())

    async def count_cars(
        self,
        *,
        make: Optional[str] = None,
        model: Optional[str] = None,
        fuel_type: Optional[str] = None,
        body_type: Optional[str] = None,
        transmission: Optional[str] = None,
    ) -> int:
        """
        Retrieves total count matching the dynamic filters for pagination metadata.
        """
        stmt = select(func.count(Car.id))

        if make:
            stmt = stmt.where(Car.make.ilike(f"%{make}%"))
        if model:
            stmt = stmt.where(Car.model.ilike(f"%{model}%"))
        if fuel_type:
            stmt = stmt.where(Car.fuel_type.ilike(fuel_type))
        if body_type:
            stmt = stmt.where(Car.body_type.ilike(body_type))
        if transmission:
            stmt = stmt.where(Car.transmission.ilike(transmission))

        result = await self.db.execute(stmt)
        return result.scalar() or 0

    async def create_car(self, car: Car) -> Car:
        """
        Inserts and saves a new Car record to the database (for API or Seeder).
        """
        self.db.add(car)
        await self.db.flush()
        return car

    async def get_recommendation_candidates(
        self,
        *,
        budget: Decimal,
        fuel_type: str,
        body_type: Optional[str] = None,
        transmission: Optional[str] = None,
    ) -> List[Car]:
        """
        Executes a single optimized SQL filter query matching preferences.
        Filters out vehicles exceeding budget + 10%.
        Filters exactly on matching fuel_type, body_type, and transmission (if defined).
        """
        # Hard limit limit: budget + 10%
        max_budget = budget * Decimal("1.10")
        
        stmt = select(Car).where(
            Car.price <= max_budget,
            Car.fuel_type.ilike(fuel_type)
        )

        if body_type:
            stmt = stmt.where(Car.body_type.ilike(body_type))
            
        if transmission:
            stmt = stmt.where(Car.transmission.ilike(transmission))

        result = await self.db.execute(stmt)
        return list(result.scalars().all())
