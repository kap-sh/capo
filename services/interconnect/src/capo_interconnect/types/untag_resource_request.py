"""Generated from Smithy shape ``com.amazonaws.interconnect#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.amazon_resource_name
    import capo_interconnect.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    arn: "capo_interconnect.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the resource from which the specified tags should be removed.</p> <p>Currently this must be an ARN for a <a>Connection</a> resource.</p>"""
    tag_keys: "capo_interconnect.types.tag_key_list.TagKeyList"
    """<p>The list of tag keys that should be removed from the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_interconnect.types.tag_key_list

    out["tagKeys"] = capo_interconnect.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_interconnect.types.tag_key_list

    out["tagKeys"] = capo_interconnect.types.tag_key_list._serialize_cbor(
        value["tag_keys"]
    )
    return out
