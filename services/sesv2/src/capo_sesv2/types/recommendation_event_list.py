"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEventList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_event

RecommendationEventList: TypeAlias = list[
    "capo_sesv2.types.recommendation_event.RecommendationEvent"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RecommendationEventList:
    import capo_sesv2.types.recommendation_event

    out: RecommendationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.recommendation_event._deserialize_json(item))
    return out


def _redact_sensitive(value: RecommendationEventList) -> list[Any]:
    import capo_sesv2.types.recommendation_event

    return [
        capo_sesv2.types.recommendation_event._redact_sensitive(item) for item in value
    ]
