"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedPlanCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.recommended_plan_code

RecommendedPlanCodeList: TypeAlias = list[
    "capo_appmonetization.types.recommended_plan_code.RecommendedPlanCode"
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedPlanCodeList) -> list:
    return list(value)


def deserialize_json(data: list) -> RecommendedPlanCodeList:
    return [item for item in data if item is not None]
