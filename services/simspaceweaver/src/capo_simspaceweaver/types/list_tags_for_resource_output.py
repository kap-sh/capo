"""Generated from Smithy shape ``com.amazonaws.simspaceweaver#ListTagsForResourceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_simspaceweaver.types.tag_map


class ListTagsForResourceOutput(TypedDict, closed=True):
    tags: NotRequired["capo_simspaceweaver.types.tag_map.TagMap"]
    """<p>The list of tags for the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceOutput:
    out: ListTagsForResourceOutput = {}  # type: ignore[typeddict-item]
    if data.get("Tags") is not None:
        import capo_simspaceweaver.types.tag_map

        out["tags"] = capo_simspaceweaver.types.tag_map._deserialize_json(data["Tags"])
    return out
