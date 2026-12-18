"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ListFlowExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_alias_identifier
    import capo_bedrock_agent_runtime.types.flow_identifier
    import capo_bedrock_agent_runtime.types.max_results
    import capo_bedrock_agent_runtime.types.next_token


class ListFlowExecutionsRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent_runtime.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow to list executions for.</p>"""
    flow_alias_identifier: NotRequired[
        "capo_bedrock_agent_runtime.types.flow_alias_identifier.FlowAliasIdentifier"
    ]
    """<p>The unique identifier of the flow alias to list executions for.</p>"""
    max_results: NotRequired["capo_bedrock_agent_runtime.types.max_results.MaxResults"]
    """<p>The maximum number of flow executions to return in a single response. If more executions exist than the specified <code>maxResults</code> value, a token is included in the response so that the remaining results can be retrieved.</p>"""
    next_token: NotRequired["capo_bedrock_agent_runtime.types.next_token.NextToken"]
    """<p>A token to retrieve the next set of results. This value is returned in the response if more results are available.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListFlowExecutionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFlowExecutionsRequest:
    out: ListFlowExecutionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("flowIdentifier") is not None:
        out["flow_identifier"] = data["flowIdentifier"]
    else:
        out["flow_identifier"] = ""
    if data.get("flowAliasIdentifier") is not None:
        out["flow_alias_identifier"] = data["flowAliasIdentifier"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
