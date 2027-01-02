"""Generated from Smithy shape ``com.amazonaws.textract#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_textract.types.amazon_resource_name
    import capo_textract.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_textract.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) that specifies the resource to be tagged.</p>"""
    tags: "capo_textract.types.tag_map.TagMap"
    """<p>A set of tags (key-value pairs) that you want to assign to the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_textract.types.tag_map

    out["Tags"] = capo_textract.types.tag_map._serialize_aws_json_1_1(value["tags"])
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_textract.types.tag_map

    out["Tags"] = capo_textract.types.tag_map._serialize_cbor(value["tags"])
    return out
