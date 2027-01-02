"""Generated from Smithy shape ``com.amazonaws.swf#WorkflowExecutionCanceledEventAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.data
    import capo_swf.types.event_id


class WorkflowExecutionCanceledEventAttributes(TypedDict, closed=True):
    details: NotRequired["capo_swf.types.data.Data"]
    """<p>The details of the cancellation.</p>"""
    decision_task_completed_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>DecisionTaskCompleted</code> event corresponding to the decision task that resulted in the <code>CancelWorkflowExecution</code> decision for this cancellation request. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> WorkflowExecutionCanceledEventAttributes:
    out: WorkflowExecutionCanceledEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("details") is not None:
        out["details"] = data["details"]
    if data.get("decisionTaskCompletedEventId") is not None:
        out["decision_task_completed_event_id"] = data["decisionTaskCompletedEventId"]
    else:
        out["decision_task_completed_event_id"] = 0
    return out
