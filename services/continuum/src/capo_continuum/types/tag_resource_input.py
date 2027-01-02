"""Generated from Smithy shape ``com.amazonaws.continuum#TagResourceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.tag_map
    import capo_continuum.types.taggable_resource_arn


class TagResourceInput(TypedDict, closed=True):
    resource_arn: "capo_continuum.types.taggable_resource_arn.TaggableResourceArn"
    """<p>The ARN of the resource to tag.</p>"""
    tags: "capo_continuum.types.tag_map.TagMap"
    """<p>The tags to add, as a map of tag keys to tag values.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceInput) -> dict:
    out: dict = {}
    import capo_continuum.types.tag_map

    out["tags"] = capo_continuum.types.tag_map._serialize_json(value["tags"])
    return out
