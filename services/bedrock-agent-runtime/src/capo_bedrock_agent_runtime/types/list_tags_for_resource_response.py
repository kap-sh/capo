"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#ListTagsForResourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.tags_map


class ListTagsForResourceResponse(TypedDict, closed=True):
    tags: NotRequired["capo_bedrock_agent_runtime.types.tags_map.TagsMap"]
    """<p>The key-value pairs for the tags associated with the resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTagsForResourceResponse:
    out: ListTagsForResourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("tags") is not None:
        import capo_bedrock_agent_runtime.types.tags_map

        out["tags"] = capo_bedrock_agent_runtime.types.tags_map._deserialize_json(
            data["tags"]
        )
    return out
