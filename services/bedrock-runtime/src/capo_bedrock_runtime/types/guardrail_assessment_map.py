"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAssessmentMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_assessment

GuardrailAssessmentMap: TypeAlias = dict[
    "str", "capo_bedrock_runtime.types.guardrail_assessment.GuardrailAssessment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailAssessmentMap:
    out: GuardrailAssessmentMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_bedrock_runtime.types.guardrail_assessment

        out[key] = capo_bedrock_runtime.types.guardrail_assessment._deserialize_json(
            value
        )
    return out


def _redact_sensitive(value: GuardrailAssessmentMap) -> dict[str, Any]:
    import capo_bedrock_runtime.types.guardrail_assessment

    return {
        key: capo_bedrock_runtime.types.guardrail_assessment._redact_sensitive(item)
        for key, item in value.items()
    }
