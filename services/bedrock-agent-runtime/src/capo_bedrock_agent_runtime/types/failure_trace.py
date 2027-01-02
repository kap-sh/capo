"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#FailureTrace``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.failure_reason_string
    import capo_bedrock_agent_runtime.types.metadata
    import capo_bedrock_agent_runtime.types.trace_id


class FailureTrace(TypedDict, closed=True):
    trace_id: NotRequired["capo_bedrock_agent_runtime.types.trace_id.TraceId"]
    """<p>The unique identifier of the trace.</p>"""
    failure_reason: NotRequired[
        "capo_bedrock_agent_runtime.types.failure_reason_string.FailureReasonString"
    ]
    """<p>The reason the interaction failed.</p>"""
    failure_code: NotRequired["int"]
    """<p>The failure code for the trace.</p>"""
    metadata: NotRequired["capo_bedrock_agent_runtime.types.metadata.Metadata"]
    """<p>Information about the failure that occurred.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FailureTrace:
    out: FailureTrace = {}  # type: ignore[typeddict-item]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    if data.get("failureCode") is not None:
        out["failure_code"] = data["failureCode"]
    if data.get("metadata") is not None:
        import capo_bedrock_agent_runtime.types.metadata

        out["metadata"] = capo_bedrock_agent_runtime.types.metadata._deserialize_json(
            data["metadata"]
        )
    return out
