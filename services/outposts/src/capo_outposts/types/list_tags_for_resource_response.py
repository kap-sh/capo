"""Generated from Smithy shape ``com.amazonaws.outposts#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_outposts.types.tag_map.TagMap"]
    """<p>The resource tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_outposts.types.tag_map

        out["tags"] = capo_outposts.types.tag_map._deserialize_json(data["Tags"])
    return out
