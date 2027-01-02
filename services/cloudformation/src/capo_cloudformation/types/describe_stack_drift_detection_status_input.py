"""Generated from Smithy shape ``com.amazonaws.cloudformation#DescribeStackDriftDetectionStatusInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.stack_drift_detection_id


class DescribeStackDriftDetectionStatusInput(TypedDict, closed=True):
    stack_drift_detection_id: NotRequired[
        "capo_cloudformation.types.stack_drift_detection_id.StackDriftDetectionId"
    ]
    """<p>The ID of the drift detection results of this operation.</p> <p>CloudFormation generates new results, with a new drift detection ID, each time this operation is run. However, the number of drift results CloudFormation retains for any given stack, and for how long, may vary.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeStackDriftDetectionStatusInput,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "stack_drift_detection_id" in value:
        pairs.append(
            (
                f"{key_prefix}StackDriftDetectionId",
                str(value["stack_drift_detection_id"]),
            )
        )
