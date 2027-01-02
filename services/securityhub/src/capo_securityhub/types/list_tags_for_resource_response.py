"""Generated from Smithy shape ``com.amazonaws.securityhub#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_securityhub.types.tag_map.TagMap"]
    """<p>The tags associated with a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_securityhub.types.tag_map

        out["tags"] = capo_securityhub.types.tag_map._deserialize_json(data["Tags"])
    return out
