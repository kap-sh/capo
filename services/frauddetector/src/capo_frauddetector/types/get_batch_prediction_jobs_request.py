"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetBatchPredictionJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_predictions_max_page_size
    import capo_frauddetector.types.identifier
    import capo_frauddetector.types.string


class GetBatchPredictionJobsRequest(TypedDict, closed=True):
    job_id: NotRequired["capo_frauddetector.types.identifier.identifier"]
    """<p>The batch prediction job for which to get the details.</p>"""
    max_results: NotRequired[
        "capo_frauddetector.types.batch_predictions_max_page_size.batchPredictionsMaxPageSize"
    ]
    """<p>The maximum number of objects to return for the request.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next token from the previous request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetBatchPredictionJobsRequest) -> dict:
    out: dict = {}
    if "job_id" in value:
        out["jobId"] = value["job_id"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
