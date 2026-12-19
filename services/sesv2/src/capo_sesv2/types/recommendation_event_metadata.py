"""Generated from Smithy shape ``com.amazonaws.sesv2#RecommendationEventMetadata``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.recommendation_event_metadata_name
    import capo_sesv2.types.recommendation_event_metadata_values

RecommendationEventMetadata: TypeAlias = dict[
    "capo_sesv2.types.recommendation_event_metadata_name.RecommendationEventMetadataName",
    "capo_sesv2.types.recommendation_event_metadata_values.RecommendationEventMetadataValues",
]


# --- restJson1 ser/de ---
def serialize_json(input_to_serialize: RecommendationEventMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sesv2.types.recommendation_event_metadata_values

        out[key] = capo_sesv2.types.recommendation_event_metadata_values.serialize_json(
            value
        )
    return out


def deserialize_json(data: dict) -> RecommendationEventMetadata:
    out: RecommendationEventMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sesv2.types.recommendation_event_metadata_values

        out[key] = (
            capo_sesv2.types.recommendation_event_metadata_values.deserialize_json(
                value
            )
        )
    return out


def redact_sensitive(value: RecommendationEventMetadata) -> dict[str, Any]:
    import capo_sesv2.types.recommendation_event_metadata_values

    return {
        key: capo_sesv2.types.recommendation_event_metadata_values.redact_sensitive(
            item
        )
        for key, item in value.items()
    }
