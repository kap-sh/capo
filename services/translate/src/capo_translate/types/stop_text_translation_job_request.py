"""Generated from Smithy shape ``com.amazonaws.translate#StopTextTranslationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_translate.types.job_id


class StopTextTranslationJobRequest(TypedDict, closed=True):
    job_id: "capo_translate.types.job_id.JobId"
    """<p>The job ID of the job to be stopped.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopTextTranslationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopTextTranslationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out
