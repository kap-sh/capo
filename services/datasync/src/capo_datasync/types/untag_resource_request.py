"""Generated from Smithy shape ``com.amazonaws.datasync#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.tag_key_list
    import capo_datasync.types.taggable_resource_arn


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_datasync.types.taggable_resource_arn.TaggableResourceArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the resource to remove the tags from.</p>"""
    keys: "capo_datasync.types.tag_key_list.TagKeyList"
    """<p>Specifies the keys in the tags that you want to remove.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_datasync.types.tag_key_list

    out["Keys"] = capo_datasync.types.tag_key_list._serialize_aws_json_1_1(
        value["keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_datasync.types.tag_key_list

    out["Keys"] = capo_datasync.types.tag_key_list._serialize_cbor(value["keys"])
    return out
