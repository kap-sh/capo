"""Generated from Smithy shape ``com.amazonaws.pinpoint#DeleteSmsChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.sms_channel_response


class DeleteSmsChannelResponse(TypedDict, closed=True):
    sms_channel_response: NotRequired[
        "capo_pinpoint.types.sms_channel_response.SMSChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteSmsChannelResponse:
    out: DeleteSmsChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("SMSChannelResponse") is not None:
        import capo_pinpoint.types.sms_channel_response

        out["sms_channel_response"] = (
            capo_pinpoint.types.sms_channel_response._deserialize_json(
                data["SMSChannelResponse"]
            )
        )
    return out
