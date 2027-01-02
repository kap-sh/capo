"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#AgenticRetrieveMessages``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_message

AgenticRetrieveMessages: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.agentic_retrieve_message.AgenticRetrieveMessage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AgenticRetrieveMessages) -> list:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_message

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agent_runtime.types.agentic_retrieve_message._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AgenticRetrieveMessages) -> list[Any]:
    import capo_bedrock_agent_runtime.types.agentic_retrieve_message

    return [
        capo_bedrock_agent_runtime.types.agentic_retrieve_message._redact_sensitive(
            item
        )
        for item in value
    ]
