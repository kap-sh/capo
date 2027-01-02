"""Generated from Smithy shape ``com.amazonaws.backupsearch#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_backupsearch.types.tag_keys


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the resource where you want to remove tags.</p>"""
    tag_keys: "capo_backupsearch.types.tag_keys.TagKeys"
    """<p>This required parameter contains the tag keys you want to remove from the source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out
