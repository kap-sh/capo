"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListTagsForGlobalResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.__map_of_string


class ListTagsForGlobalResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_mediaconnect.types.__map_of_string.__mapOfString"]
    """<p>A map of tag keys and values associated with the global resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForGlobalResourceResponse:
    out: ListTagsForGlobalResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_mediaconnect.types.__map_of_string

        out["tags"] = capo_mediaconnect.types.__map_of_string._deserialize_json(
            data["tags"]
        )
    return out
