"""Generated from Smithy shape ``com.amazonaws.cleanrooms#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cleanrooms.types.cleanrooms_arn
    import capo_cleanrooms.types.tag_keys


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_cleanrooms.types.cleanrooms_arn.CleanroomsArn"
    """<p>The Amazon Resource Name (ARN) associated with the resource you want to remove the tag from.</p>"""
    tag_keys: "capo_cleanrooms.types.tag_keys.TagKeys"
    """<p>A list of key names of tags to be removed.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    return out
