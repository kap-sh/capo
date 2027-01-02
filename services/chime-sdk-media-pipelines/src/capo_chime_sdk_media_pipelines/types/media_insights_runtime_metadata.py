"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#MediaInsightsRuntimeMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.non_empty_string
    import capo_chime_sdk_media_pipelines.types.string

MediaInsightsRuntimeMetadata: TypeAlias = dict[
    "capo_chime_sdk_media_pipelines.types.non_empty_string.NonEmptyString",
    "capo_chime_sdk_media_pipelines.types.string.String",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MediaInsightsRuntimeMetadata) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> MediaInsightsRuntimeMetadata:
    out: MediaInsightsRuntimeMetadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
