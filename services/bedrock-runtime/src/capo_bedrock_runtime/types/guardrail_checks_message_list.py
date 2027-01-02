"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksMessageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_message

GuardrailChecksMessageList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_checks_message.GuardrailChecksMessage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksMessageList) -> list:
    import capo_bedrock_runtime.types.guardrail_checks_message

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.guardrail_checks_message._serialize_json(item)
        )
    return out


def _redact_sensitive(value: GuardrailChecksMessageList) -> list[Any]:
    import capo_bedrock_runtime.types.guardrail_checks_message

    return [
        capo_bedrock_runtime.types.guardrail_checks_message._redact_sensitive(item)
        for item in value
    ]
