"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListWorkflowBuildVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.pagination_token
    import capo_imagebuilder.types.workflow_summary_list


class ListWorkflowBuildVersionsResponse(TypedDict, closed=True):
    workflow_summary_list: NotRequired[
        "capo_imagebuilder.types.workflow_summary_list.WorkflowSummaryList"
    ]
    """<p>A list that contains metadata for the build versions of the workflow resource specified in the request.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowBuildVersionsResponse:
    out: ListWorkflowBuildVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("workflowSummaryList") is not None:
        import capo_imagebuilder.types.workflow_summary_list

        out["workflow_summary_list"] = (
            capo_imagebuilder.types.workflow_summary_list._deserialize_json(
                data["workflowSummaryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
