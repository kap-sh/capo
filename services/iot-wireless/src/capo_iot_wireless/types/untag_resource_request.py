"""Generated from Smithy shape ``com.amazonaws.iotwireless#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.amazon_resource_name
    import capo_iot_wireless.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_iot_wireless.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the resource to remove tags from.</p>"""
    tag_keys: "capo_iot_wireless.types.tag_key_list.TagKeyList"
    """<p>A list of the keys of the tags to remove from the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
