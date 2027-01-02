"""Generated from Smithy shape ``com.amazonaws.comprehend#StopKeyPhrasesDetectionJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.job_id


class StopKeyPhrasesDetectionJobRequest(TypedDict, closed=True):
    job_id: "capo_comprehend.types.job_id.JobId"
    """<p>The identifier of the key phrases detection job to stop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopKeyPhrasesDetectionJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopKeyPhrasesDetectionJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out
