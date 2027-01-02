"""Generated from Smithy shape ``com.amazonaws.omics#ListWorkflowVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.workflow_version_list
    import capo_omics.types.workflow_version_list_token


class ListWorkflowVersionsResponse(TypedDict, closed=True):
    items: NotRequired["capo_omics.types.workflow_version_list.WorkflowVersionList"]
    """<p>A list of workflow version items.</p>"""
    next_token: NotRequired[
        "capo_omics.types.workflow_version_list_token.WorkflowVersionListToken"
    ]
    """<p>A pagination token that's included if more results are available.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowVersionsResponse:
    out: ListWorkflowVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_omics.types.workflow_version_list

        out["items"] = capo_omics.types.workflow_version_list._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
