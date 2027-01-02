"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#Streams``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.stream_configuration

Streams: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.stream_configuration.StreamConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: Streams) -> list:
    import capo_chime_sdk_media_pipelines.types.stream_configuration

    out: list = []
    for item in value:
        out.append(
            capo_chime_sdk_media_pipelines.types.stream_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> Streams:
    import capo_chime_sdk_media_pipelines.types.stream_configuration

    out: Streams = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_media_pipelines.types.stream_configuration._deserialize_json(
                item
            )
        )
    return out
