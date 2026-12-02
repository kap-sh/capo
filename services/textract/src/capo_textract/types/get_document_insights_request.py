"""Generated from Smithy shape ``com.amazonaws.textract#GetDocumentInsightsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.job_arn


class GetDocumentInsightsRequest(TypedDict, closed=True):
    job_arn: "capo_textract.types.job_arn.JobArn"
    """<p>The Amazon Resource Name (ARN) of the document insights job to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetDocumentInsightsRequest) -> dict:
    out: dict = {}
    out["JobArn"] = value["job_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetDocumentInsightsRequest:
    out: GetDocumentInsightsRequest = {}  # type: ignore[typeddict-item]
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    else:
        out["job_arn"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetDocumentInsightsRequest) -> dict:
    out: dict = {}
    out["JobArn"] = value["job_arn"]
    return out


def deserialize_cbor(data: dict) -> GetDocumentInsightsRequest:
    out: GetDocumentInsightsRequest = {}  # type: ignore[typeddict-item]
    if data.get("JobArn") is not None:
        out["job_arn"] = data["JobArn"]
    else:
        out["job_arn"] = ""
    return out
