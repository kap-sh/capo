"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#ListPublishersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_agent_registry_control.types.next_token
    import capo_agent_registry_control.types.publisher_summary_list


class ListPublishersResponse(TypedDict, closed=True):
    items: (
        "capo_agent_registry_control.types.publisher_summary_list.PublisherSummaryList"
    )
    """<p>Summaries of the publishers on this page of results.</p>"""
    next_token: NotRequired["capo_agent_registry_control.types.next_token.NextToken"]
    """<p>The token to use to get the next page of results. Absent when there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPublishersResponse:
    out: ListPublishersResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_agent_registry_control.types.publisher_summary_list

        out["items"] = (
            capo_agent_registry_control.types.publisher_summary_list._deserialize_json(
                data["items"]
            )
        )
    else:
        out["items"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
