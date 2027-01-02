"""Generated from Smithy shape ``com.amazonaws.connect#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.arn
    import capo_connect.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: "capo_connect.types.tag_map.TagMap"
    """<p>The tags used to organize, track, or control access for this resource. For example, { "Tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_connect.types.tag_map

    out["tags"] = capo_connect.types.tag_map._serialize_json(value["tags"])
    return out
