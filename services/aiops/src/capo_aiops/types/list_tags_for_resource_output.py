"""Generated from Smithy shape ``com.amazonaws.aiops#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_aiops.types.tags


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_aiops.types.tags.Tags"]
    """<p>The list of tag keys and values associated with the resource you specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_aiops.types.tags

        out["tags"] = capo_aiops.types.tags._deserialize_json(data["tags"])
    return out
