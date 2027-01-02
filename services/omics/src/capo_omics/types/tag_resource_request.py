"""Generated from Smithy shape ``com.amazonaws.omics#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.tag_arn
    import capo_omics.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_omics.types.tag_arn.TagArn"
    """<p>The resource's ARN.</p>"""
    tags: "capo_omics.types.tag_map.TagMap"
    """<p>Tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_omics.types.tag_map

    out["tags"] = capo_omics.types.tag_map._serialize_json(value["tags"])
    return out
