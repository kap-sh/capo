"""Generated from Smithy shape ``com.amazonaws.resiliencehub#AlarmRecommendationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.alarm_recommendation

AlarmRecommendationList: TypeAlias = list[
    "capo_resiliencehub.types.alarm_recommendation.AlarmRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AlarmRecommendationList:
    import capo_resiliencehub.types.alarm_recommendation

    out: AlarmRecommendationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehub.types.alarm_recommendation._deserialize_json(item)
        )
    return out
