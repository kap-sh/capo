"""Generated from Smithy shape ``com.amazonaws.swf#CancelWorkflowExecutionDecisionAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_swf.types.data


class CancelWorkflowExecutionDecisionAttributes(TypedDict, closed=True):
    details: NotRequired["capo_swf.types.data.Data"]
    """<p> Details of the cancellation.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelWorkflowExecutionDecisionAttributes) -> dict:
    out: dict = {}
    if "details" in value:
        out["details"] = value["details"]
    return out
