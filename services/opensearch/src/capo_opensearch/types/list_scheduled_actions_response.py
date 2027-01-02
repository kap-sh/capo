"""Generated from Smithy shape ``com.amazonaws.opensearch#ListScheduledActionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.next_token
    import capo_opensearch.types.scheduled_actions_list


class ListScheduledActionsResponse(TypedDict, closed=True):
    scheduled_actions: NotRequired[
        "capo_opensearch.types.scheduled_actions_list.ScheduledActionsList"
    ]
    """<p>A list of actions that are scheduled for the domain.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListScheduledActionsResponse:
    out: ListScheduledActionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ScheduledActions") is not None:
        import capo_opensearch.types.scheduled_actions_list

        out["scheduled_actions"] = (
            capo_opensearch.types.scheduled_actions_list._deserialize_json(
                data["ScheduledActions"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
