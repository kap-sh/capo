"""Generated from Smithy shape ``com.amazonaws.assurance#ChatOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.chat_event_stream
    import capo_assurance.types.chat_sequence_number
    import capo_assurance.types.chat_session_id


class ChatOutput(TypedDict, closed=True):
    event_stream: "capo_assurance.types.chat_event_stream.ChatEventStream"
    """<p>The stream of chat events returned by the agent.</p>"""
    session_id: "capo_assurance.types.chat_session_id.ChatSessionId"
    """<p>The ID of the session. If you omitted <code>sessionId</code> in the request, use this value to continue the session in subsequent calls.</p>"""
    sequence_number: "capo_assurance.types.chat_sequence_number.ChatSequenceNumber"
    """<p>The updated sequence number for this session. Pass this value as <code>expectedSequenceNumber</code> on your next call.</p>"""


def _redact_sensitive(value: ChatOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "event_stream" in value:
        out["event_stream"] = "*** Streaming Data Redacted ***"
    return out
