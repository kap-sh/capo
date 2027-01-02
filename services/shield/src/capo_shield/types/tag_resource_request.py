"""Generated from Smithy shape ``com.amazonaws.shield#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.resource_arn
    import capo_shield.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_shield.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource that you want to add or update tags for.</p>"""
    tags: "capo_shield.types.tag_list.TagList"
    """<p>The tags that you want to modify or add to the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_shield.types.tag_list

    out["Tags"] = capo_shield.types.tag_list._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_shield.types.tag_list

    out["Tags"] = capo_shield.types.tag_list._serialize_cbor(value["tags"])
    return out
