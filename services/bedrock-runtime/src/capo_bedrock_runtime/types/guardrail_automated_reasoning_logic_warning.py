"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAutomatedReasoningLogicWarning``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_logic_warning_type
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list


class GuardrailAutomatedReasoningLogicWarning(TypedDict, closed=True):
    type: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_logic_warning_type.GuardrailAutomatedReasoningLogicWarningType"
    ]
    """<p>The category of the detected logical issue, such as statements that are always true or always false.</p>"""
    premises: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list.GuardrailAutomatedReasoningStatementList"
    ]
    """<p>The logical statements that serve as premises under which the claims are validated.</p>"""
    claims: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list.GuardrailAutomatedReasoningStatementList"
    ]
    """<p>The logical statements that are validated while assuming the policy and premises.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailAutomatedReasoningLogicWarning:
    out: GuardrailAutomatedReasoningLogicWarning = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_logic_warning_type

        out["type"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_logic_warning_type._deserialize_json(
                data["type"]
            )
        )
    if data.get("premises") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list

        out["premises"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list._deserialize_json(
                data["premises"]
            )
        )
    if data.get("claims") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list

        out["claims"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list._deserialize_json(
                data["claims"]
            )
        )
    return out


def _redact_sensitive(value: GuardrailAutomatedReasoningLogicWarning) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "premises" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list

        out["premises"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list._redact_sensitive(
                value["premises"]
            )
        )
    if "claims" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list

        out["claims"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list._redact_sensitive(
                value["claims"]
            )
        )
    return out
