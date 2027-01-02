"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeDocumentClassificationJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.job_id


class DescribeDocumentClassificationJobRequest(TypedDict, closed=True):
    job_id: "capo_comprehend.types.job_id.JobId"
    """<p>The identifier that Amazon Comprehend generated for the job. The <code>StartDocumentClassificationJob</code> operation returns this identifier in its response.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDocumentClassificationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeDocumentClassificationJobRequest) -> dict:
    out: dict = {}
    out["JobId"] = value["job_id"]
    return out
