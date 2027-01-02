"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.workflow_summaries


class ListWorkflowsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token returned from a call to this API to indicate the next batch of results to return, if any.</p>"""
    items: NotRequired["capo_codecatalyst.types.workflow_summaries.WorkflowSummaries"]
    """<p>Information about the workflows in a project.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_codecatalyst.types.workflow_summaries

        out["items"] = capo_codecatalyst.types.workflow_summaries._deserialize_json(
            data["items"]
        )
    return out
