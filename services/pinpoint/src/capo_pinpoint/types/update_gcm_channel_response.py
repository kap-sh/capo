"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateGcmChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.gcm_channel_response


class UpdateGcmChannelResponse(TypedDict, closed=True):
    gcm_channel_response: NotRequired[
        "capo_pinpoint.types.gcm_channel_response.GCMChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGcmChannelResponse:
    out: UpdateGcmChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("GCMChannelResponse") is not None:
        import capo_pinpoint.types.gcm_channel_response

        out["gcm_channel_response"] = (
            capo_pinpoint.types.gcm_channel_response._deserialize_json(
                data["GCMChannelResponse"]
            )
        )
    return out
