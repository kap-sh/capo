"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#Messages``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.message

Messages: TypeAlias = list["capo_bedrock_agent_runtime.types.message.Message"]


# --- restJson1 ser/de ---
def _serialize_json(value: Messages) -> list:
    import capo_bedrock_agent_runtime.types.message

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent_runtime.types.message._serialize_json(item))
    return out


def _redact_sensitive(value: Messages) -> list[Any]:
    import capo_bedrock_agent_runtime.types.message

    return [
        capo_bedrock_agent_runtime.types.message._redact_sensitive(item)
        for item in value
    ]
