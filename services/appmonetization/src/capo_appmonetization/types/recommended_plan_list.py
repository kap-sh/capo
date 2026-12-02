"""Generated from Smithy shape ``com.amazonaws.appmonetization#RecommendedPlanList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.recommended_plan

RecommendedPlanList: TypeAlias = list[
    "capo_appmonetization.types.recommended_plan.RecommendedPlan"
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendedPlanList) -> list:
    import capo_appmonetization.types.recommended_plan

    out: list = []
    for item in value:
        out.append(capo_appmonetization.types.recommended_plan.serialize_json(item))
    return out


def deserialize_json(data: list) -> RecommendedPlanList:
    import capo_appmonetization.types.recommended_plan

    out: RecommendedPlanList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appmonetization.types.recommended_plan.deserialize_json(item))
    return out
