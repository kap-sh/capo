"""Generated from Smithy shape ``com.amazonaws.datasync#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.input_tag_list
    import capo_datasync.types.taggable_resource_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_datasync.types.taggable_resource_arn.TaggableResourceArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the resource to apply the tag to.</p>"""
    tags: "capo_datasync.types.input_tag_list.InputTagList"
    """<p>Specifies the tags that you want to apply to the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_datasync.types.input_tag_list

    out["Tags"] = capo_datasync.types.input_tag_list._serialize_aws_json_1_1(
        value["tags"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_datasync.types.input_tag_list

    out["Tags"] = capo_datasync.types.input_tag_list._serialize_cbor(value["tags"])
    return out
