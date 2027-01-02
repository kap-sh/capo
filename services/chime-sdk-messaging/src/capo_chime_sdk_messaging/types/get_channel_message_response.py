"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#GetChannelMessageResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_message


class GetChannelMessageResponse(TypedDict, closed=True):
    channel_message: NotRequired[
        "capo_chime_sdk_messaging.types.channel_message.ChannelMessage"
    ]
    """<p>The details of and content in the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChannelMessageResponse:
    out: GetChannelMessageResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChannelMessage") is not None:
        import capo_chime_sdk_messaging.types.channel_message

        out["channel_message"] = (
            capo_chime_sdk_messaging.types.channel_message._deserialize_json(
                data["ChannelMessage"]
            )
        )
    return out


def _redact_sensitive(value: GetChannelMessageResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "channel_message" in value:
        import capo_chime_sdk_messaging.types.channel_message

        out["channel_message"] = (
            capo_chime_sdk_messaging.types.channel_message._redact_sensitive(
                value["channel_message"]
            )
        )
    return out
