"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfChannelEngineVersionResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.channel_engine_version_response

__listOfChannelEngineVersionResponse: TypeAlias = list[
    "capo_medialive.types.channel_engine_version_response.ChannelEngineVersionResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfChannelEngineVersionResponse:
    import capo_medialive.types.channel_engine_version_response

    out: __listOfChannelEngineVersionResponse = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.channel_engine_version_response._deserialize_json(item)
        )
    return out
