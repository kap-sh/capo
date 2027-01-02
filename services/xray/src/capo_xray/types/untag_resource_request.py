"""Generated from Smithy shape ``com.amazonaws.xray#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_xray.types.amazon_resource_name
    import capo_xray.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_xray.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Number (ARN) of an X-Ray group or sampling rule.</p>"""
    tag_keys: "capo_xray.types.tag_key_list.TagKeyList"
    """<p>Keys for one or more tags that you want to remove from an X-Ray group or sampling rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_xray.types.tag_key_list

    out["TagKeys"] = capo_xray.types.tag_key_list._serialize_json(value["tag_keys"])
    return out
