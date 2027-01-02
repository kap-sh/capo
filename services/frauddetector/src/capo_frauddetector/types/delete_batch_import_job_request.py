"""Generated from Smithy shape ``com.amazonaws.frauddetector#DeleteBatchImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.identifier


class DeleteBatchImportJobRequest(TypedDict, closed=True):
    job_id: "capo_frauddetector.types.identifier.identifier"
    """<p>The ID of the batch import job to delete. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteBatchImportJobRequest) -> dict:
    out: dict = {}
    out["jobId"] = value["job_id"]
    return out
