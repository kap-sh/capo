"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanRecommendationCostStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether the costs behind the verdict are complete."""
PlanRecommendationCostStatus: TypeAlias = Literal[
    "COMPLETE",
    "INCOMPLETE",
    "NOT_CHECKED",
]


# --- restJson1 ser/de ---
def serialize_json(value: PlanRecommendationCostStatus) -> str:
    return value


def deserialize_json(data: str) -> PlanRecommendationCostStatus:
    return cast(PlanRecommendationCostStatus, data)
