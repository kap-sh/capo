"""Generated from Smithy shape ``com.amazonaws.keyspaces#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_keyspaces.types.arn
    import capo_keyspaces.types.tag_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_keyspaces.types.arn.ARN"
    """<p>The Amazon Keyspaces resource that the tags will be removed from. This value is an Amazon Resource Name (ARN).</p>"""
    tags: "capo_keyspaces.types.tag_list.TagList"
    """<p>A list of existing tags to be removed from the Amazon Keyspaces resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_keyspaces.types.tag_list

    out["tags"] = capo_keyspaces.types.tag_list._serialize_aws_json_1_0(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_keyspaces.types.tag_list

    out["tags"] = capo_keyspaces.types.tag_list._serialize_cbor(value["tags"])
    return out
