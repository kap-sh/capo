"""Generated from Smithy shape ``com.amazonaws.fis#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.resource_arn
    import capo_fis.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_fis.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_fis.types.tag_map.TagMap"
    """<p>The tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_fis.types.tag_map

    out["tags"] = capo_fis.types.tag_map._serialize_json(value["tags"])
    return out
