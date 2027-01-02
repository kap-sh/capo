"""Generated from Smithy shape ``com.amazonaws.memorydb#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.key_list
    import capo_memorydb.types.string


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_memorydb.types.string.String"
    """<p>The Amazon Resource Name (ARN) of the resource to which the tags are to be removed.</p>"""
    tag_keys: "capo_memorydb.types.key_list.KeyList"
    """<p>The list of keys of the tags that are to be removed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_memorydb.types.key_list

    out["TagKeys"] = capo_memorydb.types.key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceArn"] = value["resource_arn"]
    import capo_memorydb.types.key_list

    out["TagKeys"] = capo_memorydb.types.key_list._serialize_cbor(value["tag_keys"])
    return out
