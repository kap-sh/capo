"""Generated from Smithy shape ``com.amazonaws.schemas#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string
    import capo_schemas.types.tags


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_schemas.types.__string.__string"
    """<p>The ARN of the resource.</p>"""
    tags: NotRequired["capo_schemas.types.tags.Tags"]
    """<p>Tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    if "tags" in value:
        import capo_schemas.types.tags

        out["tags"] = capo_schemas.types.tags._serialize_json(value["tags"])
    return out
