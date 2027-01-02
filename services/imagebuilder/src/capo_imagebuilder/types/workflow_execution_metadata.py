"""Generated from Smithy shape ``com.amazonaws.imagebuilder#WorkflowExecutionMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.date_time
    import capo_imagebuilder.types.nullable_boolean
    import capo_imagebuilder.types.parallel_group
    import capo_imagebuilder.types.workflow_build_version_arn
    import capo_imagebuilder.types.workflow_execution_id
    import capo_imagebuilder.types.workflow_execution_message
    import capo_imagebuilder.types.workflow_execution_status
    import capo_imagebuilder.types.workflow_step_count
    import capo_imagebuilder.types.workflow_type


class WorkflowExecutionMetadata(TypedDict, closed=True):
    workflow_build_version_arn: NotRequired[
        "capo_imagebuilder.types.workflow_build_version_arn.WorkflowBuildVersionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the workflow resource build version that ran.</p>"""
    workflow_execution_id: NotRequired[
        "capo_imagebuilder.types.workflow_execution_id.WorkflowExecutionId"
    ]
    """<p>Unique identifier that Image Builder assigns to keep track of runtime resources each time it runs a workflow.</p>"""
    type: NotRequired["capo_imagebuilder.types.workflow_type.WorkflowType"]
    """<p>Indicates what type of workflow that Image Builder ran for this runtime instance of the workflow.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.workflow_execution_status.WorkflowExecutionStatus"
    ]
    """<p>The current runtime status for this workflow.</p>"""
    message: NotRequired[
        "capo_imagebuilder.types.workflow_execution_message.WorkflowExecutionMessage"
    ]
    """<p>The runtime output message from the workflow, if applicable.</p>"""
    total_step_count: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>The total number of steps that the workflow document defines for this runtime instance of the workflow. Image Builder sets this count before any steps run. The sum of succeeded, skipped, and failed steps only reaches this total if every step finishes in one of those states.</p>"""
    total_steps_succeeded: (
        "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    )
    """<p>A runtime count for the number of steps in the workflow that ran successfully.</p>"""
    total_steps_failed: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>A runtime count for the number of steps in the workflow that failed.</p>"""
    total_steps_skipped: "capo_imagebuilder.types.workflow_step_count.WorkflowStepCount"
    """<p>A runtime count for the number of steps in the workflow that were skipped.</p>"""
    start_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when the runtime instance of this workflow started.</p>"""
    end_time: NotRequired["capo_imagebuilder.types.date_time.DateTime"]
    """<p>The timestamp when this runtime instance of the workflow finished.</p>"""
    parallel_group: NotRequired["capo_imagebuilder.types.parallel_group.ParallelGroup"]
    """<p>The name of the test group that included the test workflow resource at runtime.</p>"""
    retried: NotRequired["capo_imagebuilder.types.nullable_boolean.NullableBoolean"]
    """<p>Indicates whether a retry of the image build superseded this runtime instance of the workflow. When you retry a failed image build, Image Builder sets this flag to <code>true</code> on the original workflow executions that the retry re-ran.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkflowExecutionMetadata:
    out: WorkflowExecutionMetadata = {}  # type: ignore[typeddict-item]
    if data.get("workflowBuildVersionArn") is not None:
        out["workflow_build_version_arn"] = data["workflowBuildVersionArn"]
    if data.get("workflowExecutionId") is not None:
        out["workflow_execution_id"] = data["workflowExecutionId"]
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
    if data.get("retried") is not None:
        out["retried"] = data["retried"]
    return out
