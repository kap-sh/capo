"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelMessageStatusStructure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_message_status
    import capo_chime_sdk_messaging.types.status_detail


class ChannelMessageStatusStructure(TypedDict, closed=True):
    value: NotRequired[
        "capo_chime_sdk_messaging.types.channel_message_status.ChannelMessageStatus"
    ]
    """<p>The message status value.</p>"""
    detail: NotRequired["capo_chime_sdk_messaging.types.status_detail.StatusDetail"]
    """<p>Contains more details about the message status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelMessageStatusStructure:
    out: ChannelMessageStatusStructure = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_chime_sdk_messaging.types.channel_message_status

        out["value"] = (
            capo_chime_sdk_messaging.types.channel_message_status._deserialize_json(
                data["Value"]
            )
        )
    if data.get("Detail") is not None:
        out["detail"] = data["Detail"]
    return out
