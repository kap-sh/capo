"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteApnsChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.apns_channel_response


class DeleteApnsChannelResponse(TypedDict, closed=True):
    apns_channel_response: NotRequired[
        "capo_pinpoint.types.apns_channel_response.APNSChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteApnsChannelResponse:
    out: DeleteApnsChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("APNSChannelResponse") is not None:
        import capo_pinpoint.types.apns_channel_response

        out["apns_channel_response"] = (
            capo_pinpoint.types.apns_channel_response._deserialize_json(
                data["APNSChannelResponse"]
            )
        )
    return out
