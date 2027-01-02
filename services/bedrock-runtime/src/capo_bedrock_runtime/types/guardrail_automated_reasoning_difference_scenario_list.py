"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAutomatedReasoningDifferenceScenarioList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario

GuardrailAutomatedReasoningDifferenceScenarioList: TypeAlias = list[
    "capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario.GuardrailAutomatedReasoningScenario"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailAutomatedReasoningDifferenceScenarioList:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario

    out: GuardrailAutomatedReasoningDifferenceScenarioList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(
    value: GuardrailAutomatedReasoningDifferenceScenarioList,
) -> list[Any]:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario

    return [
        capo_bedrock_runtime.types.guardrail_automated_reasoning_scenario._redact_sensitive(
            item
        )
        for item in value
    ]
