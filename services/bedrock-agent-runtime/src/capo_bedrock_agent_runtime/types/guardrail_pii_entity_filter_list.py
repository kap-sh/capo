"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#GuardrailPiiEntityFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter

GuardrailPiiEntityFilterList: TypeAlias = list[
    "capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter.GuardrailPiiEntityFilter"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailPiiEntityFilterList:
    import capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter

    out: GuardrailPiiEntityFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agent_runtime.types.guardrail_pii_entity_filter._deserialize_json(
                item
            )
        )
    return out
