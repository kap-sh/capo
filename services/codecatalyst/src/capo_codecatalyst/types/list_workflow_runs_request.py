"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListWorkflowRunsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.uuid
    import capo_codecatalyst.types.workflow_run_sort_criteria_list


class ListWorkflowRunsRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    workflow_id: NotRequired["capo_codecatalyst.types.uuid.Uuid"]
    """<p>The ID of the workflow. To retrieve a list of workflow IDs, use <a>ListWorkflows</a>.</p>"""
    project_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project in the space.</p>"""
    next_token: NotRequired["str"]
    """<p>A token returned from a call to this API to indicate the next batch of results to return, if any.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a <code>NextToken</code> element, which you can use to obtain additional results.</p>"""
    sort_by: NotRequired[
        "capo_codecatalyst.types.workflow_run_sort_criteria_list.WorkflowRunSortCriteriaList"
    ]
    """<p>Information used to sort the items in the returned list.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListWorkflowRunsRequest) -> dict:
    out: dict = {}
    if "sort_by" in value:
        import capo_codecatalyst.types.workflow_run_sort_criteria_list

        out["sortBy"] = (
            capo_codecatalyst.types.workflow_run_sort_criteria_list.serialize_json(
                value["sort_by"]
            )
        )
    return out


def deserialize_json(data: dict) -> ListWorkflowRunsRequest:
    out: ListWorkflowRunsRequest = {}  # type: ignore[typeddict-item]
    if data.get("spaceName") is not None:
        out["space_name"] = data["spaceName"]
    else:
        out["space_name"] = ""
    if data.get("workflowId") is not None:
        out["workflow_id"] = data["workflowId"]
    if data.get("projectName") is not None:
        out["project_name"] = data["projectName"]
    else:
        out["project_name"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("sortBy") is not None:
        import capo_codecatalyst.types.workflow_run_sort_criteria_list

        out["sort_by"] = (
            capo_codecatalyst.types.workflow_run_sort_criteria_list.deserialize_json(
                data["sortBy"]
            )
        )
    return out
