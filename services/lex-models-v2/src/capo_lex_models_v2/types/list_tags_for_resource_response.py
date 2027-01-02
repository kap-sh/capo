"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.tag_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_lex_models_v2.types.tag_map.TagMap"]
    """<p>The tags associated with a resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_lex_models_v2.types.tag_map

        out["tags"] = capo_lex_models_v2.types.tag_map._deserialize_json(data["tags"])
    return out
