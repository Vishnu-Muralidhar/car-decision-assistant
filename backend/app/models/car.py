import uuid
import datetime
from decimal import Decimal
from sqlalchemy import String, Integer, Numeric, Text, DateTime, Index, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.sql import func

class Base(DeclarativeBase):
    """Base class for all SQLAlchemy declarative models."""
    pass

class TimestampMixin:
    """
    Mixin adding timezone-aware creation and modification timestamps.
    """
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

class Car(Base, TimestampMixin):
    """
    Car ORM Model representing the denormalized 'cars' table.
    """
    __tablename__ = "cars"

    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
        nullable=False
    )
    make: Mapped[str] = mapped_column(String(100), nullable=False)
    model: Mapped[str] = mapped_column(String(100), nullable=False)
    variant: Mapped[str] = mapped_column(String(100), nullable=False)
    body_type: Mapped[str] = mapped_column(String(50), nullable=False)
    fuel_type: Mapped[str] = mapped_column(String(50), nullable=False)
    transmission: Mapped[str] = mapped_column(String(50), nullable=False)
    price: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False) # stored in absolute INR
    engine_cc: Mapped[int] = mapped_column(Integer, nullable=False)
    power_bhp: Mapped[Decimal] = mapped_column(Numeric(6, 2), nullable=False)
    torque_nm: Mapped[Decimal] = mapped_column(Numeric(6, 2), nullable=False)
    mileage_kmpl: Mapped[Decimal] = mapped_column(Numeric(5, 2), nullable=False)
    safety_rating: Mapped[int] = mapped_column(Integer, nullable=False)
    maintenance_score: Mapped[int] = mapped_column(Integer, nullable=False)
    boot_space: Mapped[int] = mapped_column(Integer, nullable=False)
    seating_capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    ground_clearance: Mapped[int] = mapped_column(Integer, nullable=False)
    review_summary: Mapped[str] = mapped_column(Text, nullable=False)
    pros: Mapped[str] = mapped_column(Text, nullable=False)
    cons: Mapped[str] = mapped_column(Text, nullable=False)
    ownership_notes: Mapped[str] = mapped_column(Text, nullable=False)

    __table_args__ = (
        Index("idx_cars_price", "price"),
        Index("idx_cars_fuel_type", "fuel_type"),
        Index("idx_cars_body_type", "body_type"),
        Index("idx_cars_transmission", "transmission"),
        Index("idx_cars_safety_rating", "safety_rating"),
        UniqueConstraint("make", "model", "variant", name="uq_cars_make_model_variant"),
    )
