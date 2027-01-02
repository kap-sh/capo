"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.amazon_resource_name
    import capo_iotfleetwise.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_iotfleetwise.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the resource.</p>"""
    tag_keys: "capo_iotfleetwise.types.tag_key_list.TagKeyList"
    """<p>A list of the keys of the tags to be removed from the resource.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_iotfleetwise.types.tag_key_list

    out["TagKeys"] = capo_iotfleetwise.types.tag_key_list._serialize_aws_json_1_0(
        value["tag_keys"]
    )
    return out
