"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#CustomOrchestrationTrace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.custom_orchestration_trace_event
    import capo_bedrock_agent_runtime.types.trace_id


class CustomOrchestrationTrace(TypedDict, closed=True):
    trace_id: NotRequired["capo_bedrock_agent_runtime.types.trace_id.TraceId"]
    """<p> The unique identifier of the trace. </p>"""
    event: NotRequired[
        "capo_bedrock_agent_runtime.types.custom_orchestration_trace_event.CustomOrchestrationTraceEvent"
    ]
    """<p> The event details used with the custom orchestration. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomOrchestrationTrace:
    out: CustomOrchestrationTrace = {}  # type: ignore[typeddict-item]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("event") is not None:
        import capo_bedrock_agent_runtime.types.custom_orchestration_trace_event

        out["event"] = (
            capo_bedrock_agent_runtime.types.custom_orchestration_trace_event._deserialize_json(
                data["event"]
            )
        )
    return out
