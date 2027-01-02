"""Generated from Smithy shape ``com.amazonaws.swf#FailWorkflowExecutionDecisionAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.data
    import capo_swf.types.failure_reason


class FailWorkflowExecutionDecisionAttributes(TypedDict, closed=True):
    reason: NotRequired["capo_swf.types.failure_reason.FailureReason"]
    """<p>A descriptive reason for the failure that may help in diagnostics.</p>"""
    details: NotRequired["capo_swf.types.data.Data"]
    """<p> Details of the failure.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FailWorkflowExecutionDecisionAttributes) -> dict:
    out: dict = {}
    if "reason" in value:
        out["reason"] = value["reason"]
    if "details" in value:
        out["details"] = value["details"]
    return out
