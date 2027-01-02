"""Generated from Smithy shape ``com.amazonaws.comprehend#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.comprehend_arn
    import capo_comprehend.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_comprehend.types.comprehend_arn.ComprehendArn"
    """<p>The Amazon Resource Name (ARN) of the given Amazon Comprehend resource to which you want to associate the tags. </p>"""
    tags: "capo_comprehend.types.tag_list.TagList"
    """<p>Tags being associated with a specific Amazon Comprehend resource. There can be a maximum of 50 tags (both existing and pending) associated with a specific resource. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_comprehend.types.tag_list

    out["Tags"] = capo_comprehend.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_comprehend.types.tag_list

    out["Tags"] = capo_comprehend.types.tag_list._serialize_cbor(value["tags"])
    return out
