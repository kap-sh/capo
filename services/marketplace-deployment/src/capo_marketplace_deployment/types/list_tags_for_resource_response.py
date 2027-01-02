"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_deployment.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_marketplace_deployment.types.tags.Tags"]
    """<p>A map of key-value pairs, where each pair represents a tag present on the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_marketplace_deployment.types.tags

        out["tags"] = capo_marketplace_deployment.types.tags._deserialize_json(
            data["tags"]
        )
    return out
