"""Generated from Smithy shape ``com.amazonaws.qapps#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qapps.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_qapps.types.tags.Tags"]
    """<p>The list of tags that are assigned to the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_qapps.types.tags

        out["tags"] = capo_qapps.types.tags._deserialize_json(data["tags"])
    return out
