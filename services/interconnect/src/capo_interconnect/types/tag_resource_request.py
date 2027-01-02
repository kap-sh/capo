"""Generated from Smithy shape ``com.amazonaws.interconnect#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_interconnect.types.amazon_resource_name
    import capo_interconnect.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    arn: "capo_interconnect.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the resource that should receive the new tags.</p> <p>Currently this must be an ARN for a <a>Connection</a> resource.</p>"""
    tags: "capo_interconnect.types.tag_map.TagMap"
    """<p>A map of tags to apply to the specified resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_interconnect.types.tag_map

    out["tags"] = capo_interconnect.types.tag_map._serialize_aws_json_1_0(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    import capo_interconnect.types.tag_map

    out["tags"] = capo_interconnect.types.tag_map._serialize_cbor(value["tags"])
    return out
