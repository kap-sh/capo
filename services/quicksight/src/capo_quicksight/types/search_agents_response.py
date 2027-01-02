"""Generated from Smithy shape ``com.amazonaws.quicksight#SearchAgentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.agent_summary_list


class SearchAgentsResponse(TypedDict, closed=True):
    agent_summaries: NotRequired[
        "capo_quicksight.types.agent_summary_list.AgentSummaryList"
    ]
    """<p>A list of agent summaries.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    request_id: NotRequired["str"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchAgentsResponse:
    out: SearchAgentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AgentSummaries") is not None:
        import capo_quicksight.types.agent_summary_list

        out["agent_summaries"] = (
            capo_quicksight.types.agent_summary_list._deserialize_json(
                data["AgentSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
