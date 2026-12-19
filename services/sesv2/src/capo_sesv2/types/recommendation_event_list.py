"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEventList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_event

RecommendationEventList: TypeAlias = list[
    "capo_sesv2.types.recommendation_event.RecommendationEvent"
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationEventList) -> list:
    import capo_sesv2.types.recommendation_event

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.recommendation_event.serialize_json(item))
    return out


def deserialize_json(data: list) -> RecommendationEventList:
    import capo_sesv2.types.recommendation_event

    out: RecommendationEventList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.recommendation_event.deserialize_json(item))
    return out


def redact_sensitive(value: RecommendationEventList) -> list[Any]:
    import capo_sesv2.types.recommendation_event

    return [
        capo_sesv2.types.recommendation_event.redact_sensitive(item) for item in value
    ]
