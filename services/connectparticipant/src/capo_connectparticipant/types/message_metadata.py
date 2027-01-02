"""Generated from Smithy shape ``com.amazonaws.connectparticipant#MessageMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectparticipant.types.chat_item_id
    import capo_connectparticipant.types.message_processing_status
    import capo_connectparticipant.types.receipts


class MessageMetadata(TypedDict, closed=True):
    message_id: NotRequired["capo_connectparticipant.types.chat_item_id.ChatItemId"]
    """<p>The identifier of the message that contains the metadata information. </p>"""
    receipts: NotRequired["capo_connectparticipant.types.receipts.Receipts"]
    """<p>The list of receipt information for a message for different recipients.</p>"""
    message_processing_status: NotRequired[
        "capo_connectparticipant.types.message_processing_status.MessageProcessingStatus"
    ]
    """<p>The status of Message Processing for the message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MessageMetadata:
    out: MessageMetadata = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("Receipts") is not None:
        import capo_connectparticipant.types.receipts

        out["receipts"] = capo_connectparticipant.types.receipts._deserialize_json(
            data["Receipts"]
        )
    if data.get("MessageProcessingStatus") is not None:
        import capo_connectparticipant.types.message_processing_status

        out["message_processing_status"] = (
            capo_connectparticipant.types.message_processing_status._deserialize_json(
                data["MessageProcessingStatus"]
            )
        )
    return out
