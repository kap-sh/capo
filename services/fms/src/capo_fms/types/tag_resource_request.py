"""Generated from Smithy shape ``com.amazonaws.fms#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fms.types.resource_arn
    import capo_fms.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_fms.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to return tags for. The Firewall Manager resources that support tagging are policies, applications lists, and protocols lists. </p>"""
    tag_list: "capo_fms.types.tag_list.TagList"
    """<p>The tags to add to the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_fms.types.tag_list

    out["TagList"] = capo_fms.types.tag_list._serialize_aws_json_1_1(value["tag_list"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_fms.types.tag_list

    out["TagList"] = capo_fms.types.tag_list._serialize_cbor(value["tag_list"])
    return out
