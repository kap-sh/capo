"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RoutingClassifierModelInvocationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.metadata
    import capo_bedrock_agent_runtime.types.raw_response
    import capo_bedrock_agent_runtime.types.trace_id


class RoutingClassifierModelInvocationOutput(TypedDict, closed=True):
    trace_id: NotRequired["capo_bedrock_agent_runtime.types.trace_id.TraceId"]
    """<p>The invocation's trace ID.</p>"""
    raw_response: NotRequired[
        "capo_bedrock_agent_runtime.types.raw_response.RawResponse"
    ]
    """<p>The invocation's raw response.</p>"""
    metadata: NotRequired["capo_bedrock_agent_runtime.types.metadata.Metadata"]
    """<p>The invocation's metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingClassifierModelInvocationOutput:
    out: RoutingClassifierModelInvocationOutput = {}  # type: ignore[typeddict-item]
    if data.get("traceId") is not None:
        out["trace_id"] = data["traceId"]
    if data.get("rawResponse") is not None:
        import capo_bedrock_agent_runtime.types.raw_response

        out["raw_response"] = (
            capo_bedrock_agent_runtime.types.raw_response._deserialize_json(
                data["rawResponse"]
            )
        )
    if data.get("metadata") is not None:
        import capo_bedrock_agent_runtime.types.metadata

        out["metadata"] = capo_bedrock_agent_runtime.types.metadata._deserialize_json(
            data["metadata"]
        )
    return out
