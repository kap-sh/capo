"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfChannelResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.channel_response

MapOfChannelResponse: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.channel_response.ChannelResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MapOfChannelResponse:
    out: MapOfChannelResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint.types.channel_response

        out[key] = capo_pinpoint.types.channel_response._deserialize_json(value)
    return out
