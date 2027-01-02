"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.tags


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_kafkaconnect.types.tags.Tags"]
    """<p>Lists the tags attached to the specified resource in the corresponding request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_kafkaconnect.types.tags

        out["tags"] = capo_kafkaconnect.types.tags._deserialize_json(data["tags"])
    return out
