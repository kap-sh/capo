"""Generated from Smithy shape ``com.amazonaws.shield#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_shield.types.resource_arn
    import capo_shield.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_shield.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource that you want to remove tags from.</p>"""
    tag_keys: "capo_shield.types.tag_key_list.TagKeyList"
    """<p>The tag key for each tag that you want to remove from the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_shield.types.tag_key_list

    out["TagKeys"] = capo_shield.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_shield.types.tag_key_list

    out["TagKeys"] = capo_shield.types.tag_key_list._serialize_cbor(value["tag_keys"])
    return out
