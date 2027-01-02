"""Generated from Smithy shape ``com.amazonaws.pinpoint#SendUsersMessagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.send_users_message_response


class SendUsersMessagesResponse(TypedDict, closed=True):
    send_users_message_response: NotRequired[
        "capo_pinpoint.types.send_users_message_response.SendUsersMessageResponse"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendUsersMessagesResponse:
    out: SendUsersMessagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SendUsersMessageResponse") is not None:
        import capo_pinpoint.types.send_users_message_response

        out["send_users_message_response"] = (
            capo_pinpoint.types.send_users_message_response._deserialize_json(
                data["SendUsersMessageResponse"]
            )
        )
    return out
