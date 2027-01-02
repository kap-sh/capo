"""Generated from Smithy shape ``com.amazonaws.frauddetector#CancelBatchPredictionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier


class CancelBatchPredictionJobRequest(TypedDict, closed=True):
    job_id: "capo_frauddetector.types.identifier.identifier"
    """<p>The ID of the batch prediction job to cancel.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelBatchPredictionJobRequest) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
