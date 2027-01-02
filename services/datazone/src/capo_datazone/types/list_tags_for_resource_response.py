"""Generated from Smithy shape ``com.amazonaws.datazone#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_datazone.types.tags.Tags"]
    """<p>The tags of the specified resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_datazone.types.tags

        out["tags"] = capo_datazone.types.tags._deserialize_json(data["tags"])
    return out
