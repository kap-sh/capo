"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListWorkflowRunsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.workflow_run_summaries


class ListWorkflowRunsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token returned from a call to this API to indicate the next batch of results to return, if any.</p>"""
    items: NotRequired[
        "capo_codecatalyst.types.workflow_run_summaries.WorkflowRunSummaries"
    ]
    """<p>Information about the runs of a workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowRunsResponse:
    out: ListWorkflowRunsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_codecatalyst.types.workflow_run_summaries

        out["items"] = capo_codecatalyst.types.workflow_run_summaries._deserialize_json(
            data["items"]
        )
    return out
