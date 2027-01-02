"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#MemorySessionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.date_timestamp
    import capo_bedrock_agent_runtime.types.memory_id
    import capo_bedrock_agent_runtime.types.session_id
    import capo_bedrock_agent_runtime.types.summary_text


class MemorySessionSummary(TypedDict, closed=True):
    memory_id: NotRequired["capo_bedrock_agent_runtime.types.memory_id.MemoryId"]
    """<p>The unique identifier of the memory where the session summary is stored.</p>"""
    session_id: NotRequired["capo_bedrock_agent_runtime.types.session_id.SessionId"]
    """<p>The identifier for this session.</p>"""
    session_start_time: NotRequired[
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    ]
    """<p>The start time for this session.</p>"""
    session_expiry_time: NotRequired[
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    ]
    """<p>The time when the memory duration for the session is set to end.</p>"""
    summary_text: NotRequired[
        "capo_bedrock_agent_runtime.types.summary_text.SummaryText"
    ]
    """<p>The summarized text for this session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MemorySessionSummary:
    out: MemorySessionSummary = {}  # type: ignore[typeddict-item]
    if data.get("memoryId") is not None:
        out["memory_id"] = data["memoryId"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("sessionStartTime") is not None:
        import capo_bedrock_agent_runtime.types.date_timestamp

        out["session_start_time"] = (
            capo_bedrock_agent_runtime.types.date_timestamp._deserialize_json(
                data["sessionStartTime"]
            )
        )
    if data.get("sessionExpiryTime") is not None:
        import capo_bedrock_agent_runtime.types.date_timestamp

        out["session_expiry_time"] = (
            capo_bedrock_agent_runtime.types.date_timestamp._deserialize_json(
                data["sessionExpiryTime"]
            )
        )
    if data.get("summaryText") is not None:
        out["summary_text"] = data["summaryText"]
    return out
