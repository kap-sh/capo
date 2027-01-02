"""Generated from Smithy shape ``com.amazonaws.iot#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.resource_arn
    import capo_iot.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_iot.types.resource_arn.ResourceArn"
    """<p>The ARN of the resource.</p>"""
    tag_keys: "capo_iot.types.tag_key_list.TagKeyList"
    """<p>A list of the keys of the tags to be removed from the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_iot.types.tag_key_list

    out["tagKeys"] = capo_iot.types.tag_key_list._serialize_json(value["tag_keys"])
    return out
