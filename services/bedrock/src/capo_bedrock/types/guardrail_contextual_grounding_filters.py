"""Generated from Smithy shape ``com.amazonaws.bedrock#GuardrailContextualGroundingFilters``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_contextual_grounding_filter

GuardrailContextualGroundingFilters: TypeAlias = list[
    "capo_bedrock.types.guardrail_contextual_grounding_filter.GuardrailContextualGroundingFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailContextualGroundingFilters:
    import capo_bedrock.types.guardrail_contextual_grounding_filter

    out: GuardrailContextualGroundingFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock.types.guardrail_contextual_grounding_filter._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: GuardrailContextualGroundingFilters) -> list[Any]:
    import capo_bedrock.types.guardrail_contextual_grounding_filter

    return [
        capo_bedrock.types.guardrail_contextual_grounding_filter._redact_sensitive(item)
        for item in value
    ]
