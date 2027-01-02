"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessMessages``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_message

HarnessMessages: TypeAlias = list[
    "capo_bedrock_agentcore.types.harness_message.HarnessMessage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessMessages) -> list:
    import capo_bedrock_agentcore.types.harness_message

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.harness_message._serialize_json(item))
    return out


def _redact_sensitive(value: HarnessMessages) -> list[Any]:
    import capo_bedrock_agentcore.types.harness_message

    return [
        capo_bedrock_agentcore.types.harness_message._redact_sensitive(item)
        for item in value
    ]
