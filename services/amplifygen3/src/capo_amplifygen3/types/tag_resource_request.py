"""Generated from Smithy shape ``com.amazonaws.amplifygen3#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.resource_arn
    import capo_amplifygen3.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_amplifygen3.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource to tag.</p>"""
    tags: "capo_amplifygen3.types.tag_map.TagMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.tag_map

    out["Tags"] = capo_amplifygen3.types.tag_map._serialize_json(value["tags"])
    return out
