"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateApnsChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.apns_channel_response


class UpdateApnsChannelResponse(TypedDict, closed=True):
    apns_channel_response: NotRequired[
        "capo_pinpoint.types.apns_channel_response.APNSChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateApnsChannelResponse:
    out: UpdateApnsChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("APNSChannelResponse") is not None:
        import capo_pinpoint.types.apns_channel_response

        out["apns_channel_response"] = (
            capo_pinpoint.types.apns_channel_response._deserialize_json(
                data["APNSChannelResponse"]
            )
        )
    return out
