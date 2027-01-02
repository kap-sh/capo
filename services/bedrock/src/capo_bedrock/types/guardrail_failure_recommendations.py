"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailFailureRecommendations``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_failure_recommendation

GuardrailFailureRecommendations: TypeAlias = list[
    "capo_bedrock.types.guardrail_failure_recommendation.GuardrailFailureRecommendation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailFailureRecommendations:
    return [item for item in data if item is not None]


def _redact_sensitive(value: GuardrailFailureRecommendations) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
