"""Generated from Smithy shape ``com.amazonaws.pinpoint#SendOTPMessageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.message_response


class SendOTPMessageResponse(TypedDict, closed=True):
    message_response: NotRequired[
        "capo_pinpoint.types.message_response.MessageResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendOTPMessageResponse:
    out: SendOTPMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageResponse") is not None:
        import capo_pinpoint.types.message_response

        out["message_response"] = (
            capo_pinpoint.types.message_response._deserialize_json(
                data["MessageResponse"]
            )
        )
    return out
