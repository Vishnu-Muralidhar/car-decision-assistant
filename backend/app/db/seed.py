import csv
import os
import asyncio
import logging
from decimal import Decimal
from sqlalchemy import select
from app.core.config import settings
from app.core.logging import setup_logging
from app.db.session import AsyncSessionLocal, engine
from app.models.car import Car

# Setup structured logging
setup_logging()
logger = logging.getLogger("app.db.seed")

# Resolve absolute path to database/cars.csv
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE_PATH = os.path.abspath(
    os.path.join(CURRENT_DIR, "..", "..", "..", "database", "cars.csv")
)

async def seed_database() -> None:
    """
    Reads records from CSV and inserts them to the database.
    Checks (make, model, variant) uniqueness to prevent duplicate insertion.
    """
    logger.info(f"Resolving CSV resource at: {CSV_FILE_PATH}")
    if not os.path.exists(CSV_FILE_PATH):
        logger.error(f"Resource missing at {CSV_FILE_PATH}. Aborting database seed.")
        print(f"Error: CSV file not found at {CSV_FILE_PATH}")
        return

    inserted_count = 0
    skipped_count = 0

    async with AsyncSessionLocal() as session:
        try:
            with open(CSV_FILE_PATH, mode="r", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    make = row["make"].strip()
                    model = row["model"].strip()
                    variant = row["variant"].strip()

                    # Query to check for existing record using business key
                    stmt = select(Car).where(
                        Car.make == make,
                        Car.model == model,
                        Car.variant == variant
                    )
                    result = await session.execute(stmt)
                    existing_car = result.scalar_one_or_none()

                    if existing_car:
                        skipped_count += 1
                        continue

                    # Create new Car instance
                    car = Car(
                        make=make,
                        model=model,
                        variant=variant,
                        body_type=row["body_type"].strip(),
                        fuel_type=row["fuel_type"].strip(),
                        transmission=row["transmission"].strip(),
                        price=Decimal(row["price"].strip()),
                        engine_cc=int(row["engine_cc"].strip()),
                        power_bhp=Decimal(row["power_bhp"].strip()),
                        torque_nm=Decimal(row["torque_nm"].strip()),
                        mileage_kmpl=Decimal(row["mileage_kmpl"].strip()),
                        safety_rating=int(row["safety_rating"].strip()),
                        maintenance_score=int(row["maintenance_score"].strip()),
                        boot_space=int(row["boot_space"].strip()),
                        seating_capacity=int(row["seating_capacity"].strip()),
                        ground_clearance=int(row["ground_clearance"].strip()),
                        review_summary=row["review_summary"].strip(),
                        pros=row["pros"].strip(),
                        cons=row["cons"].strip(),
                        ownership_notes=row["ownership_notes"].strip()
                    )
                    session.add(car)
                    inserted_count += 1

            # Commit the transaction
            await session.commit()
            logger.info(f"Database seed complete. Inserted: {inserted_count}, Skipped: {skipped_count}")
            print(f"Inserted: {inserted_count}, Skipped: {skipped_count}")

        except Exception as e:
            logger.exception("Database seed failed due to runtime exception. Rolling back.")
            await session.rollback()
            raise

if __name__ == "__main__":
    # Enable running directly: python -m app.db.seed
    asyncio.run(seed_database())
