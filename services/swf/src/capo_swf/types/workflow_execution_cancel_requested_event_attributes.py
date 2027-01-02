"""Generated from Smithy shape ``com.amazonaws.swf#WorkflowExecutionCancelRequestedEventAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.event_id
    import capo_swf.types.workflow_execution
    import capo_swf.types.workflow_execution_cancel_requested_cause


class WorkflowExecutionCancelRequestedEventAttributes(TypedDict, closed=True):
    external_workflow_execution: NotRequired[
        "capo_swf.types.workflow_execution.WorkflowExecution"
    ]
    """<p>The external workflow execution for which the cancellation was requested.</p>"""
    external_initiated_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>RequestCancelExternalWorkflowExecutionInitiated</code> event corresponding to the <code>RequestCancelExternalWorkflowExecution</code> decision to cancel this workflow execution.The source event with this ID can be found in the history of the source workflow execution. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event.</p>"""
    cause: NotRequired[
        "capo_swf.types.workflow_execution_cancel_requested_cause.WorkflowExecutionCancelRequestedCause"
    ]
    """<p>If set, indicates that the request to cancel the workflow execution was automatically generated, and specifies the cause. This happens if the parent workflow execution times out or is terminated, and the child policy is set to cancel child executions.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> WorkflowExecutionCancelRequestedEventAttributes:
    out: WorkflowExecutionCancelRequestedEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("externalWorkflowExecution") is not None:
        import capo_swf.types.workflow_execution

        out["external_workflow_execution"] = (
            capo_swf.types.workflow_execution._deserialize_aws_json_1_0(
                data["externalWorkflowExecution"]
            )
        )
    if data.get("externalInitiatedEventId") is not None:
        out["external_initiated_event_id"] = data["externalInitiatedEventId"]
    else:
        out["external_initiated_event_id"] = 0
    if data.get("cause") is not None:
        import capo_swf.types.workflow_execution_cancel_requested_cause

        out["cause"] = (
            capo_swf.types.workflow_execution_cancel_requested_cause._deserialize_aws_json_1_0(
                data["cause"]
            )
        )
    return out
