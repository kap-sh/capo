"""Generated from Smithy shape ``com.amazonaws.appmonetization#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: "capo_appmonetization.types.tag_map.TagMap"
    """The tags on the resource."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map._deserialize_json(data["tags"])
    else:
        out["tags"] = {}
    return out
