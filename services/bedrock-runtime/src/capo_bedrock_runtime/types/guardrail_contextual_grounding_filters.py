"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContextualGroundingFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_contextual_grounding_filter

GuardrailContextualGroundingFilters: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_contextual_grounding_filter.GuardrailContextualGroundingFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailContextualGroundingFilters:
    import capo_bedrock_runtime.types.guardrail_contextual_grounding_filter

    out: GuardrailContextualGroundingFilters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.guardrail_contextual_grounding_filter._deserialize_json(
                item
            )
        )
    return out
