"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContentQualifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_content_qualifier

GuardrailContentQualifierList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_content_qualifier.GuardrailContentQualifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailContentQualifierList) -> list:
    import capo_bedrock_runtime.types.guardrail_content_qualifier

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.guardrail_content_qualifier._serialize_json(item)
        )
    return out
