"""Generated from Smithy shape ``com.amazonaws.connect#ChatContactMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.count
    import capo_connect.types.duration_millis
    import capo_connect.types.nullable_boolean
    import capo_connect.types.timestamp


class ChatContactMetrics(TypedDict, closed=True):
    multi_party: NotRequired["capo_connect.types.nullable_boolean.NullableBoolean"]
    """<p>A boolean flag indicating whether multiparty chat or supervisor barge were enabled on this contact.</p>"""
    total_messages: NotRequired["capo_connect.types.count.Count"]
    """<p>The number of chat messages on the contact.</p>"""
    total_bot_messages: NotRequired["capo_connect.types.count.Count"]
    """<p>The total number of bot and automated messages on a chat contact.</p>"""
    total_bot_message_length_in_chars: NotRequired["capo_connect.types.count.Count"]
    """<p>The total number of characters from bot and automated messages on a chat contact.</p>"""
    conversation_close_time_in_millis: NotRequired[
        "capo_connect.types.duration_millis.DurationMillis"
    ]
    """<p>The time it took for a contact to end after the last customer message.</p>"""
    conversation_turn_count: NotRequired["capo_connect.types.count.Count"]
    """<p>The number of conversation turns in a chat contact, which represents the back-and-forth exchanges between customer and other participants.</p>"""
    agent_first_response_timestamp: NotRequired[
        "capo_connect.types.timestamp.Timestamp"
    ]
    """<p>The agent first response timestamp for a chat contact.</p>"""
    agent_first_response_time_in_millis: NotRequired[
        "capo_connect.types.duration_millis.DurationMillis"
    ]
    """<p>The time for an agent to respond after obtaining a chat contact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChatContactMetrics:
    out: ChatContactMetrics = {}  # type: ignore[typeddict-item]
    if data.get("MultiParty") is not None:
        out["multi_party"] = data["MultiParty"]
    if data.get("TotalMessages") is not None:
        out["total_messages"] = data["TotalMessages"]
    if data.get("TotalBotMessages") is not None:
        out["total_bot_messages"] = data["TotalBotMessages"]
    if data.get("TotalBotMessageLengthInChars") is not None:
        out["total_bot_message_length_in_chars"] = data["TotalBotMessageLengthInChars"]
    if data.get("ConversationCloseTimeInMillis") is not None:
        out["conversation_close_time_in_millis"] = data["ConversationCloseTimeInMillis"]
    if data.get("ConversationTurnCount") is not None:
        out["conversation_turn_count"] = data["ConversationTurnCount"]
    if data.get("AgentFirstResponseTimestamp") is not None:
        import capo_connect.types.timestamp

        out["agent_first_response_timestamp"] = (
            capo_connect.types.timestamp._deserialize_json(
                data["AgentFirstResponseTimestamp"]
            )
        )
    if data.get("AgentFirstResponseTimeInMillis") is not None:
        out["agent_first_response_time_in_millis"] = data[
            "AgentFirstResponseTimeInMillis"
        ]
    return out
