"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailConverseContentQualifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_converse_content_qualifier

GuardrailConverseContentQualifierList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_converse_content_qualifier.GuardrailConverseContentQualifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GuardrailConverseContentQualifierList) -> list:
    import capo_bedrock_runtime.types.guardrail_converse_content_qualifier

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_runtime.types.guardrail_converse_content_qualifier._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> GuardrailConverseContentQualifierList:
    import capo_bedrock_runtime.types.guardrail_converse_content_qualifier

    out: GuardrailConverseContentQualifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.guardrail_converse_content_qualifier._deserialize_json(
                item
            )
        )
    return out
