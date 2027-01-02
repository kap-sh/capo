"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#RequestBody``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.content_map


class RequestBody(TypedDict, closed=True):
    content: NotRequired["capo_bedrock_agent_runtime.types.content_map.ContentMap"]
    """<p>The content in the request body.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RequestBody:
    out: RequestBody = {}  # type: ignore[typeddict-item]
    if data.get("content") is not None:
        import capo_bedrock_agent_runtime.types.content_map

        out["content"] = capo_bedrock_agent_runtime.types.content_map._deserialize_json(
            data["content"]
        )
    return out
