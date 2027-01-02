"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.pagination_token
    import capo_imagebuilder.types.workflow_version_list


class ListWorkflowsResponse(TypedDict, closed=True):
    workflow_version_list: NotRequired[
        "capo_imagebuilder.types.workflow_version_list.WorkflowVersionList"
    ]
    """<p>A list of workflow versions that match the request criteria.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("workflowVersionList") is not None:
        import capo_imagebuilder.types.workflow_version_list

        out["workflow_version_list"] = (
            capo_imagebuilder.types.workflow_version_list._deserialize_json(
                data["workflowVersionList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
