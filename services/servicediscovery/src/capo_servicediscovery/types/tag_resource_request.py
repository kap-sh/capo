"""Generated from Smithy shape ``com.amazonaws.servicediscovery#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_servicediscovery.types.amazon_resource_name
    import capo_servicediscovery.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_servicediscovery.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the resource that you want to retrieve tags for.</p>"""
    tags: "capo_servicediscovery.types.tag_list.TagList"
    """<p>The tags to add to the specified resource. Specifying the tag key is required. You can set the value of a tag to an empty string, but you can't set the value of a tag to null.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_servicediscovery.types.tag_list

    out["Tags"] = capo_servicediscovery.types.tag_list._serialize_aws_json_1_1(
        value["tags"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_servicediscovery.types.tag_list

    out["Tags"] = capo_servicediscovery.types.tag_list._serialize_cbor(value["tags"])
    return out
