"""Generated from Smithy shape ``com.amazonaws.artifact#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_artifact.types.long_string_attribute
    import capo_artifact.types.tags_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_artifact.types.long_string_attribute.LongStringAttribute"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_artifact.types.tags_map.TagsMap"
    """<p>Tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_artifact.types.tags_map

    out["tags"] = capo_artifact.types.tags_map._serialize_json(value["tags"])
    return out
