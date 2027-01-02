"""Generated from Smithy shape ``com.amazonaws.tnb#UntagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.tag_keys
    import capo_tnb.types.tnb_resource_arn


class UntagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_tnb.types.tnb_resource_arn.TNBResourceArn"
    """<p>Resource ARN.</p>"""
    tag_keys: "capo_tnb.types.tag_keys.TagKeys"
    """<p>Tag keys.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UntagResourceInput) -> dict:
    out: dict = {}
    return out
