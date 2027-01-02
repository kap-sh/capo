"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAssessmentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_assessment

GuardrailAssessmentList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_assessment.GuardrailAssessment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailAssessmentList:
    import capo_bedrock_runtime.types.guardrail_assessment

    out: GuardrailAssessmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.guardrail_assessment._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: GuardrailAssessmentList) -> list[Any]:
    import capo_bedrock_runtime.types.guardrail_assessment

    return [
        capo_bedrock_runtime.types.guardrail_assessment._redact_sensitive(item)
        for item in value
    ]
