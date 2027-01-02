"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#CustomDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.inline_content


class CustomDescriptor(TypedDict, closed=True):
    inline_content: NotRequired[
        "capo_bedrock_agentcore.types.inline_content.InlineContent"
    ]
    """<p> The inline content of the custom descriptor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomDescriptor:
    out: CustomDescriptor = {}  # type: ignore[typeddict-item]
    if data.get("inlineContent") is not None:
        out["inline_content"] = data["inlineContent"]
    return out
