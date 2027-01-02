"""Generated from Smithy shape ``com.amazonaws.amp#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "str"
    """<p>The ARN of the resource to apply tags to.</p>"""
    tags: "capo_amp.types.tag_map.TagMap"
    """<p>The list of tag keys and values to associate with the resource.</p> <p>Keys must not begin with <code>aws:</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_amp.types.tag_map

    out["tags"] = capo_amp.types.tag_map._serialize_json(value["tags"])
    return out
