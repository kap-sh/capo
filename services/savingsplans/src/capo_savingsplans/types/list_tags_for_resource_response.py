"""Generated from Smithy shape ``com.amazonaws.savingsplans#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_savingsplans.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_savingsplans.types.tag_map.TagMap"]
    """<p>Information about the tags.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_savingsplans.types.tag_map

        out["tags"] = capo_savingsplans.types.tag_map._deserialize_json(data["tags"])
    return out
