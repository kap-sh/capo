"""Generated from Smithy shape ``com.amazonaws.dlm#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_dlm.types.tag_map.TagMap"]
    """<p>Information about the tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_dlm.types.tag_map

        out["tags"] = capo_dlm.types.tag_map._deserialize_json(data["Tags"])
    return out
