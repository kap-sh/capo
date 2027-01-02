"""Generated from Smithy shape ``com.amazonaws.wisdom#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_wisdom.types.arn
    import capo_wisdom.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_wisdom.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_wisdom.types.tags.Tags"
    """<p>The tags used to organize, track, or control access for this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_wisdom.types.tags

    out["tags"] = capo_wisdom.types.tags._serialize_json(value["tags"])
    return out
