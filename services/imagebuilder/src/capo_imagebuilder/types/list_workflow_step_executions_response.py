"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListWorkflowStepExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.image_build_message
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.pagination_token
    import capo_imagebuilder.types.workflow_build_version_arn
    import capo_imagebuilder.types.workflow_execution_id
    import capo_imagebuilder.types.workflow_step_executions_list


class ListWorkflowStepExecutionsResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    steps: NotRequired[
        "capo_imagebuilder.types.workflow_step_executions_list.WorkflowStepExecutionsList"
    ]
    """<p>Contains an array of runtime details that represents each step in this runtime instance of the workflow.</p>"""
    workflow_build_version_arn: NotRequired[
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    ]
    """<p>The build version Amazon Resource Name (ARN) for the Image Builder workflow resource that defines the steps for this runtime instance of the workflow.</p>"""
    workflow_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_execution_id.WorkflowExecutionId"
    ]
    """<p>The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The image build version resource Amazon Resource Name (ARN) that's associated with the specified runtime instance of the workflow.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.image_build_message.ImageBuildMessage"
    ]
    """<p>The output message from the list action, if applicable.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowStepExecutionsResponse:
    out: ListWorkflowStepExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("steps") is not None:
        import capo_imagebuilder.types.workflow_step_executions_list

        out["steps"] = (
            capo_imagebuilder.types.workflow_step_executions_list._deserialize_json(
                data["steps"]
            )
        )
    if data.get("workflowBuildVersionArn") is not None:
        out["workflow_build_version_arn"] = data["workflowBuildVersionArn"]
    if data.get("workflowExecutionId") is not None:
        out["workflow_execution_id"] = data["workflowExecutionId"]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
