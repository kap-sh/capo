"""Generated from Smithy shape ``com.amazonaws.bedrockagent#Messages``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent.types.message

Messages: TypeAlias = list["capo_bedrock_agent.types.message.Message"]


# --- restJson1 ser/de ---
def _serialize_json(value: Messages) -> list:
    import capo_bedrock_agent.types.message

    out: list = []
    for item in value:
        out.append(capo_bedrock_agent.types.message._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Messages:
    import capo_bedrock_agent.types.message

    out: Messages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agent.types.message._deserialize_json(item))
    return out


def _redact_sensitive(value: Messages) -> list[Any]:
    import capo_bedrock_agent.types.message

    return [capo_bedrock_agent.types.message._redact_sensitive(item) for item in value]
