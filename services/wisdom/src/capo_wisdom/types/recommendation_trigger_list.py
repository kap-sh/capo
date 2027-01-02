"""Generated from Smithy shape ``com.amazonaws.wisdom#RecommendationTriggerList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_wisdom.types.recommendation_trigger

RecommendationTriggerList: TypeAlias = list[
    "capo_wisdom.types.recommendation_trigger.RecommendationTrigger"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationTriggerList:
    import capo_wisdom.types.recommendation_trigger

    out: RecommendationTriggerList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wisdom.types.recommendation_trigger._deserialize_json(item))
    return out


def _redact_sensitive(value: RecommendationTriggerList) -> list[Any]:
    import capo_wisdom.types.recommendation_trigger

    return [
        capo_wisdom.types.recommendation_trigger._redact_sensitive(item)
        for item in value
    ]
