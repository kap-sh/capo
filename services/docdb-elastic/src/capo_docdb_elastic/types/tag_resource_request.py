"""Generated from Smithy shape ``com.amazonaws.docdbelastic#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_docdb_elastic.types.arn
    import capo_docdb_elastic.types.tag_map


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_docdb_elastic.types.arn.Arn"
    """<p>The ARN identifier of the elastic cluster resource.</p>"""
    tags: "capo_docdb_elastic.types.tag_map.TagMap"
    """<p>The tags that are assigned to the elastic cluster resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_docdb_elastic.types.tag_map

    out["tags"] = capo_docdb_elastic.types.tag_map._serialize_json(value["tags"])
    return out
