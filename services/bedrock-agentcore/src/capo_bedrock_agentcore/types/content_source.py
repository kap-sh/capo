"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ContentSource``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.inline_memory_content


class ContentSourceInlineMember(TypedDict, closed=True):
    inline: "capo_bedrock_agentcore.types.inline_memory_content.InlineMemoryContent"


ContentSource: TypeAlias = ContentSourceInlineMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ContentSource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentSource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "inline" in value:
        import capo_bedrock_agentcore.types.inline_memory_content

        return {
            "inline": capo_bedrock_agentcore.types.inline_memory_content._serialize_json(
                value["inline"]
            )
        }
    else:
        raise SerializationError("ContentSource: no variant present")


def _redact_sensitive(value: ContentSource) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "inline" in value:
        import capo_bedrock_agentcore.types.inline_memory_content

        out["inline"] = (
            capo_bedrock_agentcore.types.inline_memory_content._redact_sensitive(
                value["inline"]
            )
        )
    return out
