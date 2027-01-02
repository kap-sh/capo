"""Generated from Smithy shape ``com.amazonaws.pinpoint#ChannelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.map_of_channel_response


class ChannelsResponse(TypedDict, closed=True):
    channels: NotRequired[
        "capo_pinpoint.types.map_of_channel_response.MapOfChannelResponse"
    ]
    """<p>A map that contains a multipart response for each channel. For each item in this object, the ChannelType is the key and the Channel is the value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelsResponse:
    out: ChannelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Channels") is not None:
        import capo_pinpoint.types.map_of_channel_response

        out["channels"] = capo_pinpoint.types.map_of_channel_response._deserialize_json(
            data["Channels"]
        )
    return out
