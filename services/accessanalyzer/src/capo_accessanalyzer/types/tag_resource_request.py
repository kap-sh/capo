"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.tags_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to add the tag to.</p>"""
    tags: "capo_accessanalyzer.types.tags_map.TagsMap"
    """<p>The tags to add to the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_accessanalyzer.types.tags_map

    out["tags"] = capo_accessanalyzer.types.tags_map._serialize_json(value["tags"])
    return out
