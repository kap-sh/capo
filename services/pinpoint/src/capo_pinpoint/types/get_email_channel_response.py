"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetEmailChannelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.email_channel_response


class GetEmailChannelResponse(TypedDict, closed=True):
    email_channel_response: NotRequired[
        "capo_pinpoint.types.email_channel_response.EmailChannelResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEmailChannelResponse:
    out: GetEmailChannelResponse = {}  # type: ignore[typeddict-item]
    if data.get("EmailChannelResponse") is not None:
        import capo_pinpoint.types.email_channel_response

        out["email_channel_response"] = (
            capo_pinpoint.types.email_channel_response._deserialize_json(
                data["EmailChannelResponse"]
            )
        )
    return out
