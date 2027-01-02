"""Generated from Smithy shape ``com.amazonaws.imagebuilder#GetWorkflowExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.image_build_version_arn
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.parallel_group
    import capo_imagebuilder.types.workflow_build_version_arn
    import capo_imagebuilder.types.workflow_execution_id
    import capo_imagebuilder.types.workflow_execution_message
    import capo_imagebuilder.types.workflow_execution_status
    import capo_imagebuilder.types.workflow_step_count
    import capo_imagebuilder.types.workflow_type


class GetWorkflowExecutionResponse(TypedDict, closed=True):
    request_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>The request ID that uniquely identifies this request.</p>"""
    workflow_build_version_arn: NotRequired[
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the build version for the Image Builder workflow resource that defines the specified runtime instance of the workflow.</p>"""
    workflow_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_execution_id.WorkflowExecutionId"
    ]
    """<p>The unique identifier that Image Builder assigned to keep track of runtime details when it ran the workflow.</p>"""
    image_build_version_arn: NotRequired[
        "capo_imagebuilder.types.image_build_version_arn.ImageBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the image build version that owns the specified runtime instance of the workflow.</p>"""
    type: NotRequired["capo_imagebuilder.types.workflow_type.WorkflowType"]
    """<p>The type of workflow that Image Builder ran for the specified runtime instance of the workflow.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.workflow_execution_status.WorkflowExecutionStatus"
    ]
    """<p>The current runtime status for the specified runtime instance of the workflow. <code>COMPLETED</code>, <code>FAILED</code>, <code>ROLLBACK_COMPLETED</code>, <code>CANCELLED</code>, and <code>SKIPPED</code> are terminal states.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.workflow_execution_message.WorkflowExecutionMessage"
    ]
    """<p>The output message from the specified runtime instance of the workflow, if applicable.</p>"""
    total_step_count: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>The total number of steps that the workflow document defines for this runtime instance of the workflow. Image Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this total if every step finishes in one of those states.</p>"""
    total_steps_succeeded: (
        "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    )
    """<p>A runtime count for the number of steps that ran successfully in the specified runtime instance of the workflow.</p>"""
    total_steps_failed: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>A runtime count for the number of steps that failed in the specified runtime instance of the workflow.</p>"""
    total_steps_skipped: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>A runtime count for the number of steps that were skipped in the specified runtime instance of the workflow.</p>"""
    start_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the specified runtime instance of the workflow started.</p>"""
    end_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the specified runtime instance of the workflow finished.</p>"""
    parallel_group: NotRequired["capo_imagebuilder.types.parallel_group.ParallelGroup"]
    """<p>The name of the parallel group that this runtime instance of the workflow ran in, if configured. Parallel groups apply only to test workflows.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetWorkflowExecutionResponse:
    out: GetWorkflowExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("requestId") is not None:
        out["request_id"] = data["requestId"]
    if data.get("workflowBuildVersionArn") is not None:
        out["workflow_build_version_arn"] = data["workflowBuildVersionArn"]
    if data.get("workflowExecutionId") is not None:
        out["workflow_execution_id"] = data["workflowExecutionId"]
    if data.get("imageBuildVersionArn") is not None:
        out["image_build_version_arn"] = data["imageBuildVersionArn"]
    if data.get("type") is not None:
        import capo_imagebuilder.types.workflow_type

        out["type"] = capo_imagebuilder.types.workflow_type._deserialize_json(
            data["type"]
        )
    if data.get("status") is not None:
        import capo_imagebuilder.types.workflow_execution_status

        out["status"] = (
            capo_imagebuilder.types.workflow_execution_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("totalStepCount") is not None:
        out["total_step_count"] = data["totalStepCount"]
    else:
        out["total_step_count"] = 0
    if data.get("totalStepsSucceeded") is not None:
        out["total_steps_succeeded"] = data["totalStepsSucceeded"]
    else:
        out["total_steps_succeeded"] = 0
    if data.get("totalStepsFailed") is not None:
        out["total_steps_failed"] = data["totalStepsFailed"]
    else:
        out["total_steps_failed"] = 0
    if data.get("totalStepsSkipped") is not None:
        out["total_steps_skipped"] = data["totalStepsSkipped"]
    else:
        out["total_steps_skipped"] = 0
    if data.get("startTime") is not None:
        out["start_time"] = data["startTime"]
    if data.get("endTime") is not None:
        out["end_time"] = data["endTime"]
    if data.get("parallelGroup") is not None:
        out["parallel_group"] = data["parallelGroup"]
    return out
