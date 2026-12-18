"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ListFlowExecutionEventsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.flow_alias_identifier
    import capo_bedrock_agent_runtime.types.flow_execution_event_type
    import capo_bedrock_agent_runtime.types.flow_execution_identifier
    import capo_bedrock_agent_runtime.types.flow_identifier
    import capo_bedrock_agent_runtime.types.max_results
    import capo_bedrock_agent_runtime.types.next_token


class ListFlowExecutionEventsRequest(TypedDict, closed=True):
    flow_identifier: "capo_bedrock_agent_runtime.types.flow_identifier.FlowIdentifier"
    """<p>The unique identifier of the flow.</p>"""
    flow_alias_identifier: (
        "capo_bedrock_agent_runtime.types.flow_alias_identifier.FlowAliasIdentifier"
    )
    """<p>The unique identifier of the flow alias used for the execution.</p>"""
    execution_identifier: "capo_bedrock_agent_runtime.types.flow_execution_identifier.FlowExecutionIdentifier"
    """<p>The unique identifier of the flow execution.</p>"""
    max_results: NotRequired["capo_bedrock_agent_runtime.types.max_results.MaxResults"]
    """<p>The maximum number of events to return in a single response. If more events exist than the specified maxResults value, a token is included in the response so that the remaining results can be retrieved.</p>"""
    next_token: NotRequired["capo_bedrock_agent_runtime.types.next_token.NextToken"]
    """<p>A token to retrieve the next set of results. This value is returned in the response if more results are available.</p>"""
    event_type: "capo_bedrock_agent_runtime.types.flow_execution_event_type.FlowExecutionEventType"
    """<p>The type of events to retrieve. Specify <code>Node</code> for node-level events or <code>Flow</code> for flow-level events.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListFlowExecutionEventsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFlowExecutionEventsRequest:
    out: ListFlowExecutionEventsRequest = {}  # type: ignore[typeddict-item]
    if data.get("flowIdentifier") is not None:
        out["flow_identifier"] = data["flowIdentifier"]
    else:
        out["flow_identifier"] = ""
    if data.get("flowAliasIdentifier") is not None:
        out["flow_alias_identifier"] = data["flowAliasIdentifier"]
    else:
        out["flow_alias_identifier"] = ""
    if data.get("executionIdentifier") is not None:
        out["execution_identifier"] = data["executionIdentifier"]
    else:
        out["execution_identifier"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("eventType") is not None:
        import capo_bedrock_agent_runtime.types.flow_execution_event_type

        out["event_type"] = (
            capo_bedrock_agent_runtime.types.flow_execution_event_type.deserialize_json(
                data["eventType"]
            )
        )
    else:
        import typing

        out["event_type"] = typing.cast(
            "capo_bedrock_agent_runtime.types.flow_execution_event_type.FlowExecutionEventType",
            "",
        )
    return out
