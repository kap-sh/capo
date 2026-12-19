"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEventMetadataValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_event_metadata_value

RecommendationEventMetadataValues: TypeAlias = list[
    "capo_sesv2.types.recommendation_event_metadata_value.RecommendationEventMetadataValue"
]


# --- restJson1 ser/de ---
def serialize_json(value: RecommendationEventMetadataValues) -> list:
    return list(value)


def deserialize_json(data: list) -> RecommendationEventMetadataValues:
    return [item for item in data if item is not None]


def redact_sensitive(value: RecommendationEventMetadataValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
