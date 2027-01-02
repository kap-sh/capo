"""Generated from Smithy shape ``com.amazonaws.assurance#ChatSessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.chat_sequence_number
    import capo_assurance.types.chat_session_id


class ChatSessionSummary(TypedDict, closed=True):
    session_id: "capo_assurance.types.chat_session_id.ChatSessionId"
    """<p>The identifier of the chat session.</p>"""
    last_message_at: "datetime.datetime"
    """<p>The timestamp of the most recent message in the session.</p>"""
    sequence_number: "capo_assurance.types.chat_sequence_number.ChatSequenceNumber"
    """<p>The current sequence number for the session.</p>"""


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ChatSessionSummary:
    out: ChatSessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    else:
        out["session_id"] = ""
    if data.get("lastMessageAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["last_message_at"] = (
            capo_assurance.types._prelude.timestamp._deserialize_cbor(
                data["lastMessageAt"]
            )
        )
    else:
        import datetime

        out["last_message_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("sequenceNumber") is not None:
        out["sequence_number"] = data["sequenceNumber"]
    else:
        out["sequence_number"] = 0
    return out
