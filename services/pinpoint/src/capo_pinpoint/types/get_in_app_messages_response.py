"""Generated from Smithy shape ``com.amazonaws.pinpoint#GetInAppMessagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.in_app_messages_response


class GetInAppMessagesResponse(TypedDict, closed=True):
    in_app_messages_response: NotRequired[
        "capo_pinpoint.types.in_app_messages_response.InAppMessagesResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetInAppMessagesResponse:
    out: GetInAppMessagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("InAppMessagesResponse") is not None:
        import capo_pinpoint.types.in_app_messages_response

        out["in_app_messages_response"] = (
            capo_pinpoint.types.in_app_messages_response._deserialize_json(
                data["InAppMessagesResponse"]
            )
        )
    return out
