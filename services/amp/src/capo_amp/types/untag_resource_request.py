"""Generated from Smithy shape ``com.amazonaws.amp#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource from which to remove a tag.</p>"""
    tag_keys: "capo_amp.types.tag_keys.TagKeys"
    """<p>The keys of the tags to remove.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
