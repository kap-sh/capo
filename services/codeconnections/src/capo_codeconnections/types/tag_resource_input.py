"""Generated from Smithy shape ``com.amazonaws.codeconnections#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.amazon_resource_name
    import capo_codeconnections.types.tag_list


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_codeconnections.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource to which you want to add or update tags.</p>"""
    tags: "capo_codeconnections.types.tag_list.TagList"
    """<p>The tags you want to modify or add to the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_codeconnections.types.tag_list

    out["Tags"] = capo_codeconnections.types.tag_list._serialize_aws_json_1_0(
        value["tags"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceInput) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_codeconnections.types.tag_list

    out["Tags"] = capo_codeconnections.types.tag_list._serialize_cbor(value["tags"])
    return out
