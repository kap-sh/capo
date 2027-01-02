"""Generated from Smithy shape ``com.amazonaws.connectparticipant#MessageProcessingMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.message_processing_status


class MessageProcessingMetadata(TypedDict, closed=True):
    message_processing_status: NotRequired[
        "capo_connectparticipant.types.message_processing_status.MessageProcessingStatus"
    ]
    """<p>The status of Message Processing for the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageProcessingMetadata:
    out: MessageProcessingMetadata = {}  # type: ignore[typeddict-item]
    if data.get("MessageProcessingStatus") is not None:
        import capo_connectparticipant.types.message_processing_status

        out["message_processing_status"] = (
            capo_connectparticipant.types.message_processing_status._deserialize_json(
                data["MessageProcessingStatus"]
            )
        )
    return out
