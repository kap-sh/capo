"""Generated from Smithy shape ``com.amazonaws.mediapackage#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage.types.__map_of__string


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_mediapackage.types.__map_of__string.__mapOf__string"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_mediapackage.types.__map_of__string

        out["tags"] = capo_mediapackage.types.__map_of__string._deserialize_json(
            data["tags"]
        )
    return out
