"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAutomatedReasoningTranslationAmbiguousFinding``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list


class GuardrailAutomatedReasoningTranslationAmbiguousFinding(TypedDict, closed=True):
    options: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list.GuardrailAutomatedReasoningTranslationOptionList"
    ]
    """<p>Different logical interpretations that were detected during translation of the input.</p>"""
    difference_scenarios: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list.GuardrailAutomatedReasoningDifferenceScenarioList"
    ]
    """<p>Scenarios showing how the different translation options differ in meaning.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> GuardrailAutomatedReasoningTranslationAmbiguousFinding:
    out: GuardrailAutomatedReasoningTranslationAmbiguousFinding = {}  # type: ignore[typeddict-item]
    if data.get("options") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list

        out["options"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list._deserialize_json(
                data["options"]
            )
        )
    if data.get("differenceScenarios") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list

        out["difference_scenarios"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list._deserialize_json(
                data["differenceScenarios"]
            )
        )
    return out


def _redact_sensitive(
    value: GuardrailAutomatedReasoningTranslationAmbiguousFinding,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "options" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list

        out["options"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_option_list._redact_sensitive(
                value["options"]
            )
        )
    if "difference_scenarios" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list

        out["difference_scenarios"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_difference_scenario_list._redact_sensitive(
                value["difference_scenarios"]
            )
        )
    return out
