"""Generated from Smithy shape ``com.amazonaws.repostspace#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_repostspace.types.arn
    import capo_repostspace.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_repostspace.types.arn.Arn"
    """<p>The ARN of the resource.</p>"""
    tag_keys: "capo_repostspace.types.tag_key_list.TagKeyList"
    """<p>The key values of the tag.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
