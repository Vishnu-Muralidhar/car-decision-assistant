import logging
from typing import Dict, Any
from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.car_repository import CarRepository
from app.services.scoring_service import ScoringService
from app.services.narrative_service import NarrativeService

logger = logging.getLogger(__name__)

class RecommendationService:
    """
    Service coordinating the recommendation process.
    Validates, fetches, scores, ranks, and packages recommendations.
    """
    def __init__(self, db: AsyncSession) -> None:
        self.repo = CarRepository(db)
        self.scoring_service = ScoringService()
        self.narrative_service = NarrativeService()

    async def get_recommendations(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Coordinates the pipeline to score, rank, and shortlist matching cars.
        
        Args:
            payload: Dict parsed from RecommendationRequest containing preferences.
            
        Returns:
            Dict matching the RecommendationListResponse schema format.
        """
        budget = Decimal(str(payload["budget"]))
        fuel_type = payload["fuel_type"]
        body_type = payload.get("body_type")
        transmission = payload.get("transmission")
        primary_usage = payload["primary_usage"]
        priorities = payload["priorities"]  # Dictionary of priority settings

        logger.info(f"Generating recommendations for budget={budget}, fuel={fuel_type}, usage={primary_usage}")

        # 1. SQL Hard filtering candidates
        candidates = await self.repo.get_recommendation_candidates(
            budget=budget,
            fuel_type=fuel_type,
            body_type=body_type,
            transmission=transmission
        )

        if not candidates:
            logger.info("No candidates matched the SQL hard filters.")
            return {"recommendations": []}

        # 2. In-memory scoring using weights & relative normalizations
        scored = self.scoring_service.calculate_scores(
            candidates=candidates,
            priorities=priorities,
            budget=budget,
            primary_usage=primary_usage
        )

        # 3. Rank cars by overall score (highest first)
        scored.sort(key=lambda x: x["overall_score"], reverse=True)

        # 4. Limit shortlist to Top 5
        shortlist = scored[:5]

        # 5. Hydrate narratives concurrently using NarrativeService
        shortlist = await self.narrative_service.generate_narratives(shortlist, primary_usage)

        # 6. Format details into response model contracts
        results = []
        for item in shortlist:
            car = item["car"]
            results.append({
                "id": car.id,
                "make": car.make,
                "model": car.model,
                "variant": car.variant,
                "body_type": car.body_type,
                "fuel_type": car.fuel_type,
                "transmission": car.transmission,
                "price": car.price,
                "overall_score": item["overall_score"],
                "score_breakdown": item["score_breakdown"],
                "decision_reason": item["decision_reason"],
                "ai_explanation": item["ai_explanation"]
            })

        logger.info(f"Returned {len(results)} ranked recommendations.")
        return {"recommendations": results}
