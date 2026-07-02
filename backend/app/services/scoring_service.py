import logging
from typing import List, Dict, Any
from decimal import Decimal

logger = logging.getLogger(__name__)

class ScoringService:
    """
    Stateless recommendation scoring engine.
    Calculates dynamic priority-weighted scores and generates deterministic match justifications.
    """
    def __init__(self) -> None:
        pass

    def calculate_scores(
        self,
        candidates: List[Any],
        priorities: Dict[str, int],
        budget: Decimal,
        primary_usage: str
    ) -> List[Dict[str, Any]]:
        """
        Calculates dynamic weighted scores out of 100 max points for candidate cars.
        
        Args:
            candidates: List of Car ORM objects.
            priorities: Dict containing 'safety', 'mileage', 'maintenance', 'performance', 'features'.
            budget: User's absolute target budget in Decimal.
            primary_usage: User's selected usage scenario.
            
        Returns:
            List of dicts containing the original car and the calculated score details.
        """
        if not candidates:
            return []

        # 1. Dynamic Priority Weight Normalization (distributing 65 points)
        base_allocations = {
            "safety": 25.0,
            "mileage": 15.0,
            "maintenance": 15.0,
            "performance": 10.0
        }

        # Calculate denominator for weight distribution
        weighted_sum = sum(
            base_allocations[k] * priorities.get(k, 3) 
            for k in base_allocations
        )

        # Dynamic max point bounds per category
        m_bounds = {}
        for cat, base in base_allocations.items():
            user_slider = priorities.get(cat, 3)
            # Prevent division by zero if all weights are somehow configured as 0
            m_bounds[cat] = 65.0 * (base * user_slider) / (weighted_sum if weighted_sum > 0 else 1.0)

        # 2. Extract min/max bounds for relative normalization
        mileages = [float(car.mileage_kmpl) for car in candidates]
        powers = [float(car.power_bhp) for car in candidates]

        min_mileage = min(mileages) if mileages else 0.0
        max_mileage = max(mileages) if mileages else 0.0
        min_power = min(powers) if powers else 0.0
        max_power = max(powers) if powers else 0.0

        scored_list = []
        usage_lower = primary_usage.lower()

        # 3. Score calculation per candidate car
        for car in candidates:
            price_f = float(car.price)
            budget_f = float(budget)

            # --- Category 1: Budget Match (Max 20 Points) ---
            if price_f <= budget_f:
                raw_budget = 0.8 + 0.2 * (price_f / budget_f)
            else:
                raw_budget = 1.0 - 10.0 * ((price_f - budget_f) / budget_f)
            
            raw_budget = max(0.0, min(1.0, raw_budget))
            score_budget = raw_budget * 20.0

            # --- Category 2: Safety (Max Dynamic Points) ---
            raw_safety = float(car.safety_rating) / 5.0
            raw_safety = max(0.0, min(1.0, raw_safety))
            score_safety = raw_safety * m_bounds["safety"]

            # --- Category 3: Mileage (Max Dynamic Points) ---
            if max_mileage == min_mileage:
                raw_mileage = 1.0
            else:
                raw_mileage = (float(car.mileage_kmpl) - min_mileage) / (max_mileage - min_mileage)
            
            raw_mileage = max(0.0, min(1.0, raw_mileage))
            score_mileage = raw_mileage * m_bounds["mileage"]

            # --- Category 4: Maintenance (Max Dynamic Points) ---
            raw_maintenance = (10.0 - float(car.maintenance_score)) / 9.0
            raw_maintenance = max(0.0, min(1.0, raw_maintenance))
            score_maintenance = raw_maintenance * m_bounds["maintenance"]

            # --- Category 5: Performance (Max Dynamic Points) ---
            if max_power == min_power:
                raw_performance = 1.0
            else:
                raw_performance = (float(car.power_bhp) - min_power) / (max_power - min_power)
            
            raw_performance = max(0.0, min(1.0, raw_performance))
            score_performance = raw_performance * m_bounds["performance"]

            # --- Category 6: Usage Match (Max 15 Points) ---
            if "family" in usage_lower:
                seating_ok = 1.0 if car.seating_capacity >= 5 else 0.6
                safety_ok = 1.0 if car.safety_rating >= 4 else 0.4
                boot_ok = 1.0 if car.boot_space >= 350 else 0.6
                raw_usage = 0.5 * seating_ok + 0.3 * safety_ok + 0.2 * boot_ok
            elif "city" in usage_lower or "commute" in usage_lower:
                auto_ok = 1.0 if "automatic" in car.transmission.lower() else 0.4
                mileage_ok = 1.0 if car.mileage_kmpl >= 17.0 else 0.5
                raw_usage = 0.5 * auto_ok + 0.5 * mileage_ok
            elif "highway" in usage_lower or "weekend" in usage_lower:
                power_ok = 1.0 if car.power_bhp >= 110 else 0.5
                safety_ok = 1.0 if car.safety_rating >= 4 else 0.4
                gc_ok = 1.0 if car.ground_clearance >= 175 else 0.5
                raw_usage = 0.4 * power_ok + 0.3 * safety_ok + 0.3 * gc_ok
            else:
                # Default fallback
                raw_usage = 0.5
                
            raw_usage = max(0.0, min(1.0, raw_usage))
            score_usage = raw_usage * 15.0

            # Sum and round score
            overall_score = score_budget + score_safety + score_mileage + score_maintenance + score_performance + score_usage
            overall_score = round(max(0.0, min(100.0, overall_score)), 1)

            # 4. Generate Deterministic Reasons
            strong_matches = []
            tradeoffs = []

            # Pricing
            if price_f <= budget_f * 0.90:
                strong_matches.append("Excellent pricing well within your budget limit")
            elif price_f > budget_f:
                tradeoffs.append("Priced above your target budget (utilizes flex allowance)")

            # Safety
            if car.safety_rating == 5:
                strong_matches.append("Maximum 5-star safety crash rating")
            elif car.safety_rating <= 2:
                tradeoffs.append("Sub-optimal safety rating (below 3 stars)")

            # Mileage
            if car.mileage_kmpl >= 19.0:
                strong_matches.append("Exceptional fuel economy (above 19 kmpl)")
            elif car.mileage_kmpl < 14.0:
                tradeoffs.append("High fuel consumption details")

            # Transmission (City use)
            if "city" in usage_lower or "commute" in usage_lower:
                if "automatic" in car.transmission.lower():
                    strong_matches.append("Convenient automatic transmission for heavy traffic")
                else:
                    tradeoffs.append("Manual gearbox could cause driving fatigue in city traffic")

            # Maintenance
            if car.maintenance_score <= 2:
                strong_matches.append("Very low annual estimated maintenance costs")
            elif car.maintenance_score >= 5:
                tradeoffs.append("Premium estimated service and maintenance expenses")

            # Performance
            if car.power_bhp >= 115:
                strong_matches.append("Strong engine performance (above 115 BHP)")

            # Family (space)
            if "family" in usage_lower:
                if car.seating_capacity >= 7:
                    strong_matches.append("Spacious 3-row layout for seating up to 7 passengers")
                if car.boot_space >= 450:
                    strong_matches.append("Massive luggage boot capacity (450L+)")

            # Fallbacks if list is empty
            if not strong_matches:
                strong_matches.append("Balanced specifications profile")
            if not tradeoffs:
                tradeoffs.append("No major trade-offs detected")

            scored_list.append({
                "car": car,
                "overall_score": overall_score,
                "score_breakdown": {
                    "budget_match": round(score_budget, 1),
                    "safety": round(score_safety, 1),
                    "mileage": round(score_mileage, 1),
                    "maintenance": round(score_maintenance, 1),
                    "performance": round(score_performance, 1),
                    "usage_match": round(score_usage, 1)
                },
                "decision_reason": {
                    "strong_matches": strong_matches,
                    "tradeoffs": tradeoffs
                }
            })

        return scored_list
