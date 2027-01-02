"""Generated from Smithy shape ``com.amazonaws.frauddetector#CancelBatchImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier


class CancelBatchImportJobRequest(TypedDict, closed=True):
    job_id: "capo_frauddetector.types.identifier.identifier"
    """<p> The ID of an in-progress batch import job to cancel. </p> <p>Amazon Fraud Detector will throw an error if the batch import job is in <code>FAILED</code>, <code>CANCELED</code>, or <code>COMPLETED</code> state.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelBatchImportJobRequest) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
