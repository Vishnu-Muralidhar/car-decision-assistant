import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.services.recommendation_service import RecommendationService
from app.schemas.recommend_schemas import RecommendationRequest, RecommendationListResponse, ErrorResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/recommend", tags=["recommendations"])

@router.post(
    "",
    response_model=RecommendationListResponse,
    status_code=status.HTTP_200_OK,
    responses={
        status.HTTP_400_BAD_REQUEST: {"model": ErrorResponse},
        status.HTTP_404_NOT_FOUND: {"model": ErrorResponse},
        status.HTTP_500_INTERNAL_SERVER_ERROR: {"model": ErrorResponse}
    },
    summary="Submit preferences to retrieve deterministic, ranked recommendations"
)
async def generate_recommendations(
    request: RecommendationRequest,
    db: AsyncSession = Depends(get_db)
):
    """
    Submits preference sliders and filters to score, rank, and retrieve top 5 matching cars.
    """
    try:
        service = RecommendationService(db)
        # Parse Pydantic request to basic dictionary
        payload = request.model_dump()
        results = await service.get_recommendations(payload)

        if not results.get("recommendations"):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="No vehicles found matching your specifications."
            )

        return results

    except HTTPException:
        # Re-raise standard HTTPExceptions to preserve status codes
        raise
    except ValueError as e:
        logger.error(f"Value/Validation error in recommendation flow: {e}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Invalid preferences criteria: {str(e)}"
        )
    except Exception as e:
        logger.exception("Unexpected exception inside recommendation engine execution")
        # Mask internal error traces to prevent leakage of details
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while processing recommendations. Please contact support."
        )
