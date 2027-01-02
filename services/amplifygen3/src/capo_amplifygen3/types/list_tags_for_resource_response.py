"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: "capo_amplifygen3.types.tag_map.TagMap"
    """<p>The tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_amplifygen3.types.tag_map

        out["tags"] = capo_amplifygen3.types.tag_map._deserialize_json(data["Tags"])
    else:
        out["tags"] = {}
    return out
