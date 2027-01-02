"""Generated from Smithy shape ``com.amazonaws.comprehend#DescribeDatasetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.comprehend_dataset_arn


class DescribeDatasetRequest(TypedDict, closed=True):
    dataset_arn: "capo_comprehend.types.comprehend_dataset_arn.ComprehendDatasetArn"
    """<p>The ARN of the dataset.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeDatasetRequest) -> dict:
    out: dict = {}
    out["DatasetArn"] = value["dataset_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeDatasetRequest) -> dict:
    out: dict = {}
    out["DatasetArn"] = value["dataset_arn"]
    return out
