"""Generated from Smithy shape ``com.amazonaws.omics#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_list
    import capo_omics.types.workflow_list_token


class ListWorkflowsResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.workflow_list.WorkflowList"]
    """<p>A list of workflow items.</p>"""
    next_token: NotRequired["capo_omics.types.workflow_list_token.WorkflowListToken"]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.workflow_list

        out["items"] = capo_omics.types.workflow_list._deserialize_json(data["items"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
