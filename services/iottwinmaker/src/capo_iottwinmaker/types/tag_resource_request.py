"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.tag_map
    import capo_iottwinmaker.types.twin_maker_arn


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_iottwinmaker.types.twin_maker_arn.TwinMakerArn"
    """<p>The ARN of the resource.</p>"""
    tags: "capo_iottwinmaker.types.tag_map.TagMap"
    """<p>Metadata to add to this resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceARN"] = value["resource_arn"]
    import capo_iottwinmaker.types.tag_map

    out["tags"] = capo_iottwinmaker.types.tag_map._serialize_json(value["tags"])
    return out
