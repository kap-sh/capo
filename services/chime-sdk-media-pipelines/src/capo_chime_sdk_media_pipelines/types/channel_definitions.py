"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#ChannelDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_media_pipelines.types.channel_definition

ChannelDefinitions: TypeAlias = list[
    "capo_chime_sdk_media_pipelines.types.channel_definition.ChannelDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ChannelDefinitions) -> list:
    import capo_chime_sdk_media_pipelines.types.channel_definition

    out: list = []
    for item in value:
        out.append(
            capo_chime_sdk_media_pipelines.types.channel_definition._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ChannelDefinitions:
    import capo_chime_sdk_media_pipelines.types.channel_definition

    out: ChannelDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_media_pipelines.types.channel_definition._deserialize_json(
                item
            )
        )
    return out
