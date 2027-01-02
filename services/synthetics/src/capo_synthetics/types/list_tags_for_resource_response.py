"""Generated from Smithy shape ``com.amazonaws.synthetics#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_synthetics.types.tag_map.TagMap"]
    """<p>The list of tag keys and values associated with the resource that you specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_synthetics.types.tag_map

        out["tags"] = capo_synthetics.types.tag_map._deserialize_json(data["Tags"])
    return out
