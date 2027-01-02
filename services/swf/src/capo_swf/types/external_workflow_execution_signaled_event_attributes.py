"""Generated from Smithy shape ``com.amazonaws.swf#ExternalWorkflowExecutionSignaledEventAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_swf.errors import DeserializationError

if TYPE_CHECKING:
    import capo_swf.types.event_id
    import capo_swf.types.workflow_execution


class ExternalWorkflowExecutionSignaledEventAttributes(TypedDict, closed=True):
    workflow_execution: "capo_swf.types.workflow_execution.WorkflowExecution"
    """<p>The external workflow execution that the signal was delivered to.</p>"""
    initiated_event_id: "capo_swf.types.event_id.EventId"
    """<p>The ID of the <code>SignalExternalWorkflowExecutionInitiated</code> event corresponding to the <code>SignalExternalWorkflowExecution</code> decision to request this signal. This information can be useful for diagnosing problems by tracing back the chain of events leading up to this event.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ExternalWorkflowExecutionSignaledEventAttributes:
    out: ExternalWorkflowExecutionSignaledEventAttributes = {}  # type: ignore[typeddict-item]
    if data.get("workflowExecution") is not None:
        import capo_swf.types.workflow_execution

        out["workflow_execution"] = (
            capo_swf.types.workflow_execution._deserialize_aws_json_1_0(
                data["workflowExecution"]
            )
        )
    else:
        raise DeserializationError(
            "ExternalWorkflowExecutionSignaledEventAttributes.workflow_execution required"
        )
    if data.get("initiatedEventId") is not None:
        out["initiated_event_id"] = data["initiatedEventId"]
    else:
        out["initiated_event_id"] = 0
    return out
