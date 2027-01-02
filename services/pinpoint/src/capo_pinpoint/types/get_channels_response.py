"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetChannelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.channels_response


class GetChannelsResponse(TypedDict, closed=True):
    channels_response: NotRequired[
        "capo_pinpoint.types.channels_response.ChannelsResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChannelsResponse:
    out: GetChannelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelsResponse") is not None:
        import capo_pinpoint.types.channels_response

        out["channels_response"] = (
            capo_pinpoint.types.channels_response._deserialize_json(
                data["ChannelsResponse"]
            )
        )
    return out
