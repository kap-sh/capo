"""Generated from Smithy shape ``com.amazonaws.m2#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_m2.types.arn
    import capo_m2.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_m2.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_m2.types.tag_map.TagMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_m2.types.tag_map

    out["tags"] = capo_m2.types.tag_map._serialize_json(value["tags"])
    return out
