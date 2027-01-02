"""Generated from Smithy shape ``com.amazonaws.securityagent#ListAgentSpacesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.agent_space_summary_list
    import capo_securityagent.types.next_token


class ListAgentSpacesOutput(TypedDict, closed=True):
    agent_space_summaries: NotRequired[
        "capo_securityagent.types.agent_space_summary_list.AgentSpaceSummaryList"
    ]
    """<p>The list of agent space summaries.</p>"""
    next_token: NotRequired["capo_securityagent.types.next_token.NextToken"]
    """<p>A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the nextToken value returned from the previous request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAgentSpacesOutput:
    out: ListAgentSpacesOutput = {}  # type: ignore[typeddict-item]
    if data.get("agentSpaceSummaries") is not None:
        import capo_securityagent.types.agent_space_summary_list

        out["agent_space_summaries"] = (
            capo_securityagent.types.agent_space_summary_list._deserialize_json(
                data["agentSpaceSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
