"""Generated from Smithy shape ``com.amazonaws.translate#DescribeTextTranslationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_translate.types.job_id


class DescribeTextTranslationJobRequest(TypedDict, closed=True):
    job_id: "capo_translate.types.job_id.JobId"
    """<p>The identifier that Amazon Translate generated for the job. The <a>StartTextTranslationJob</a> operation returns this identifier in its response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeTextTranslationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeTextTranslationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out
