"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListWorkflowExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_message
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.pagination_token
    import capo_imagebuilder.types.workflow_executions_list


class ListWorkflowExecutionsResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    workflow_executions: NotRequired[
        "capo_imagebuilder.types.workflow_executions_list.WorkflowExecutionsList"
    ]
    """<p>An array of runtime details that represents each time a workflow ran for the requested image build version. Image Builder retains workflow execution records for a limited time, so this array can be empty for older image build versions.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The resource Amazon Resource Name (ARN) of the image build version for which you requested a list of workflow runtime details.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.image_build_message.ImageBuildMessage"
    ]
    """<p>The failure reason for the image build version, if it's in a failed state. This comes from the image itself, not from an individual workflow, so it's available even when no workflow executions remain for the image.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowExecutionsResponse:
    out: ListWorkflowExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("workflowExecutions") is not None:
        import capo_imagebuilder.types.workflow_executions_list

        out["workflow_executions"] = (
            capo_imagebuilder.types.workflow_executions_list._deserialize_json(
                data["workflowExecutions"]
            )
        )
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
