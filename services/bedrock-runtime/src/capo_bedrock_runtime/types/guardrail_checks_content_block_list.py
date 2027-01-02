"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailChecksContentBlockList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_checks_content_block

GuardrailChecksContentBlockList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_checks_content_block.GuardrailChecksContentBlock"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailChecksContentBlockList) -> list:
    import capo_bedrock_runtime.types.guardrail_checks_content_block

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.guardrail_checks_content_block._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: GuardrailChecksContentBlockList) -> list[Any]:
    import capo_bedrock_runtime.types.guardrail_checks_content_block

    return [
        capo_bedrock_runtime.types.guardrail_checks_content_block._redact_sensitive(
            item
        )
        for item in value
    ]
