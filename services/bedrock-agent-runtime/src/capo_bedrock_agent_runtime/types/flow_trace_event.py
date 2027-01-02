"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FlowTraceEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_bedrock_agent_runtime._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_trace


class FlowTraceEvent(TypedDict, closed=True):
    trace: "capo_bedrock_agent_runtime.types.flow_trace.FlowTrace"
    """<p>The trace object containing information about an input or output for a node in the flow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowTraceEvent:
    out: FlowTraceEvent = {}  # type: ignore[typeddict-item]
    if data.get("trace") is not None:
        import capo_bedrock_agent_runtime.types.flow_trace

        out["trace"] = capo_bedrock_agent_runtime.types.flow_trace._deserialize_json(
            data["trace"]
        )
    else:
        out["trace"] = {"$unknown": {"name": ""}}
    return out


def _deserialize_event_json(message: Message) -> FlowTraceEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: FlowTraceEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out


def _redact_sensitive(value: FlowTraceEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "trace" in value:
        out["trace"] = "*** Sensitive Data Redacted ***"
    return out
