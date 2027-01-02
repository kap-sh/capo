"""Generated from Smithy shape ``com.amazonaws.comprehend#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.comprehend_arn


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_comprehend.types.comprehend_arn.ComprehendArn"
    """<p>The Amazon Resource Name (ARN) of the given Amazon Comprehend resource you are querying. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    return out
