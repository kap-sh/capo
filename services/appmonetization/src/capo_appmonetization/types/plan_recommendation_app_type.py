"""Generated from Smithy shape ``com.amazonaws.appmonetization#PlanRecommendationAppType``."""

from typing import Literal, TypeAlias, cast

"""The kind of app, which sets the usage and value benchmarks used in the recommendation."""
PlanRecommendationAppType: TypeAlias = Literal[
    "INFRASTRUCTURE",
    "DAILY_WORKFLOW",
    "PERIODIC_WORKFLOW",
    "POINT_UTILITY",
    "CREATIVE",
    "API_WRAPPER",
]


# --- restJson1 ser/de ---
def serialize_json(value: PlanRecommendationAppType) -> str:
    return value


def deserialize_json(data: str) -> PlanRecommendationAppType:
    return cast(PlanRecommendationAppType, data)
