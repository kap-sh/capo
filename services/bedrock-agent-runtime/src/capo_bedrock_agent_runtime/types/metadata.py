"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#Metadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.date_timestamp
    import capo_bedrock_agent_runtime.types.usage


class Metadata(TypedDict, closed=True):
    start_time: NotRequired[
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    ]
    """<p>In the final response, <code>startTime</code> is the start time of the agent invocation operation.</p>"""
    end_time: NotRequired[
        "capo_bedrock_agent_runtime.types.date_timestamp.DateTimestamp"
    ]
    """<p>In the final response, <code>endTime</code> is the end time of the agent invocation operation.</p>"""
    total_time_ms: NotRequired["int"]
    """<p> The total execution time for the specific invocation being processed (model, knowledge base, guardrail, agent collaborator, or code interpreter). It represents how long the individual invocation took.</p>"""
    operation_total_time_ms: NotRequired["int"]
    """<p>The total time it took for the agent to complete execution. This field is only set for the final response.</p>"""
    client_request_id: NotRequired["str"]
    """<p>A unique identifier associated with the downstream invocation. This ID can be used for tracing, debugging, and identifying specific invocations in customer logs or systems.</p>"""
    usage: NotRequired["capo_bedrock_agent_runtime.types.usage.Usage"]
    """<p>Specific to model invocation and contains details about the usage of a foundation model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metadata:
    out: Metadata = {}  # type: ignore[typeddict-item]
    if data.get("startTime") is not None:
        import datetime

        out["start_time"] = datetime.datetime.fromisoformat(
            data["startTime"].replace("Z", "+00:00")
        )
    if data.get("endTime") is not None:
        import datetime

        out["end_time"] = datetime.datetime.fromisoformat(
            data["endTime"].replace("Z", "+00:00")
        )
    if data.get("totalTimeMs") is not None:
        out["total_time_ms"] = data["totalTimeMs"]
    if data.get("operationTotalTimeMs") is not None:
        out["operation_total_time_ms"] = data["operationTotalTimeMs"]
    if data.get("clientRequestId") is not None:
        out["client_request_id"] = data["clientRequestId"]
    if data.get("usage") is not None:
        import capo_bedrock_agent_runtime.types.usage

        out["usage"] = capo_bedrock_agent_runtime.types.usage._deserialize_json(
            data["usage"]
        )
    return out
