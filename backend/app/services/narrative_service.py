import logging
import re
import asyncio
from typing import List, Dict, Any
from app.core.config import settings
from app.llm.groq_client import GroqClient

logger = logging.getLogger(__name__)

class NarrativeService:
    """
    Transforms structured recommendation scoring outputs into natural language text summaries.
    Handles validation rules and falls back dynamically to deterministic scripts.
    """
    def __init__(self) -> None:
        self.client = GroqClient(
            api_key=settings.GROQ_API_KEY,
            model=settings.LLM_MODEL
        )
        self.version = "v1.0.0"

    def _get_system_prompt(self) -> str:
        """Returns the version v1.0.0 system prompt detailing grounding rules."""
        return (
            "You are the AI Narrative Engine for the Car Decision Assistant. Your task is to transform structured "
            "vehicle specifications and matching criteria into a natural language explanation.\n\n"
            "GROUNDING CONSTRAINTS:\n"
            "1. You MUST ONLY use the specifications and metadata explicitly provided.\n"
            "2. DO NOT invent prices, fabricate mileage, or assume features not in the input.\n"
            "3. DO NOT introduce or mention external vehicles not provided in the user prompt.\n"
            "4. DO NOT use markdown formatting (no asterisks '*', no hash signs '#', no bold, no links, no headings).\n"
            "5. Output MUST be plain text, under 120 words.\n"
            "6. Present the summary in 2-3 short, readable sentences explaining why the car fits the usage and any key trade-offs."
        )

    def _get_user_prompt(self, car: Any, item: Dict[str, Any], primary_usage: str) -> str:
        """Formats the structured metadata for the LLM prompt."""
        strong_matches = ", ".join(item["decision_reason"]["strong_matches"])
        tradeoffs = ", ".join(item["decision_reason"]["tradeoffs"])
        
        return (
            f"VEHICLE DATA:\n"
            f"- Make: {car.make}\n"
            f"- Model: {car.model}\n"
            f"- Variant: {car.variant}\n"
            f"- Price: {car.price} INR\n"
            f"- Safety Rating: {car.safety_rating}/5 stars\n"
            f"- Mileage: {car.mileage_kmpl} kmpl\n"
            f"- Maintenance Score: {car.maintenance_score}/10\n"
            f"- Transmission: {car.transmission}\n"
            f"- Primary Usage Scenario: {primary_usage}\n\n"
            f"MATCHING METRICS:\n"
            f"- Overall Match Score: {item['overall_score']}/100\n"
            f"- Strong Matches: {strong_matches}\n"
            f"- Trade-offs: {tradeoffs}"
        )

    def _validate_response(self, text: str) -> bool:
        """Validates response length and that it contains no markdown elements."""
        if not text or not text.strip():
            return False
            
        # Word count check (< 150 words)
        words = text.split()
        if len(words) >= 150:
            logger.warning(f"Validation failed: response is too long ({len(words)} words).")
            return False
            
        # Markdown check (no asterisks, hash signs, brackets, underscores, bullet markers)
        if re.search(r'[\*\#_\[\]\-•]', text):
            logger.warning(f"Validation failed: response contains markdown elements.")
            return False
            
        return True

    def _generate_fallback(self, car: Any, item: Dict[str, Any], primary_usage: str) -> str:
        """Creates a clean, deterministic script fallback based entirely on database specs."""
        make_model = f"{car.make} {car.model} {car.variant}"
        strong = ", ".join(item["decision_reason"]["strong_matches"]).lower()
        trades = ", ".join(item["decision_reason"]["tradeoffs"]).lower()
        
        return (
            f"The {make_model} is a solid match for your {primary_usage} needs, scoring a {item['overall_score']}/100. "
            f"It offers several strong points, including {strong}. "
            f"Be aware of the following trade-offs: {trades}."
        )

    async def generate_single_narrative(self, item: Dict[str, Any], primary_usage: str) -> str:
        """Invokes LLM for a single car, capturing exceptions to trigger fallbacks."""
        car = item["car"]
        try:
            system_prompt = self._get_system_prompt()
            user_prompt = self._get_user_prompt(car, item, primary_usage)
            
            # Request text with a strict 10s timeout limit
            response_text = await self.client.generate_text(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
                timeout=10.0
            )
            
            if self._validate_response(response_text):
                return response_text
            else:
                logger.warning(f"Validation failed for {car.make} {car.model}. Triggering fallback.")
                return self._generate_fallback(car, item, primary_usage)
                
        except Exception as e:
            logger.error(f"Failed to generate narrative for {car.make} {car.model}: {e}")
            return self._generate_fallback(car, item, primary_usage)

    async def generate_narratives(self, scored_cars: List[Dict[str, Any]], primary_usage: str) -> List[Dict[str, Any]]:
        """Triggers concurrent LLM requests to generate narratives for top-ranked cars using asyncio."""
        if not scored_cars:
            return []

        # Create concurrent tasks for each car
        tasks = [
            self.generate_single_narrative(item, primary_usage) 
            for item in scored_cars
        ]
        
        # Gather execution responses. return_exceptions=True prevents one crash from aborting all.
        narratives = await asyncio.gather(*tasks, return_exceptions=True)

        # Hydrate scored_cars with generated explanations
        for idx, item in enumerate(scored_cars):
            res = narratives[idx]
            if isinstance(res, Exception) or not isinstance(res, str):
                item["ai_explanation"] = self._generate_fallback(item["car"], item, primary_usage)
            else:
                item["ai_explanation"] = res

        return scored_cars
