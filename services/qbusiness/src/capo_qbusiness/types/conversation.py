"""Generated from Smithy shape ``com.amazonaws.qbusiness#Conversation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.conversation_title
    import capo_qbusiness.types.timestamp


class Conversation(TypedDict, closed=True):
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p>The identifier of the Amazon Q Business conversation.</p>"""
    title: NotRequired["capo_qbusiness.types.conversation_title.ConversationTitle"]
    """<p>The title of the conversation.</p>"""
    start_time: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The start time of the conversation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Conversation:
    out: Conversation = {}  # type: ignore[typeddict-item]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("startTime") is not None:
        import capo_qbusiness.types.timestamp

        out["start_time"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["startTime"]
        )
    return out
