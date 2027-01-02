"""Generated from Smithy shape ``com.amazonaws.cloudformation#DetectStackDriftOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudformation._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_drift_detection_id


class DetectStackDriftOutput(TypedDict, closed=True):
    stack_drift_detection_id: NotRequired[
        "capo_cloudformation.types.stack_drift_detection_id.StackDriftDetectionId"
    ]
    """<p>The ID of the drift detection results of this operation.</p> <p>CloudFormation generates new results, with a new drift detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any given stack, and for how long, may vary.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DetectStackDriftOutput:
    out: DetectStackDriftOutput = {}  # type: ignore[typeddict-item]
    child_stack_drift_detection_id = el.find("StackDriftDetectionId")
    if child_stack_drift_detection_id is not None:
        out["stack_drift_detection_id"] = str(child_stack_drift_detection_id.text or "")
    return out
