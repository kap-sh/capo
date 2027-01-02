"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailAutomatedReasoningTranslation``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list
    import capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_confidence


class GuardrailAutomatedReasoningTranslation(TypedDict, closed=True):
    premises: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list.GuardrailAutomatedReasoningStatementList"
    ]
    """<p>The logical statements that serve as the foundation or assumptions for the claims.</p>"""
    claims: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_statement_list.GuardrailAutomatedReasoningStatementList"
    ]
    """<p>The logical statements that are being validated against the premises and policy rules.</p>"""
    untranslated_premises: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list.GuardrailAutomatedReasoningInputTextReferenceList"
    ]
    """<p>References to portions of the original input text that correspond to the premises but could not be fully translated.</p>"""
    untranslated_claims: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list.GuardrailAutomatedReasoningInputTextReferenceList"
    ]
    """<p>References to portions of the original input text that correspond to the claims but could not be fully translated.</p>"""
    confidence: NotRequired[
        "capo_bedrock_runtime.types.guardrail_automated_reasoning_translation_confidence.GuardrailAutomatedReasoningTranslationConfidence"
    ]
    """<p>A confidence score between 0 and 1 indicating how certain the system is about the logical translation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GuardrailAutomatedReasoningTranslation:
    out: GuardrailAutomatedReasoningTranslation = {}  # type: ignore[typeddict-item]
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
    if data.get("untranslatedPremises") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list

        out["untranslated_premises"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list._deserialize_json(
                data["untranslatedPremises"]
            )
        )
    if data.get("untranslatedClaims") is not None:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list

        out["untranslated_claims"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list._deserialize_json(
                data["untranslatedClaims"]
            )
        )
    if data.get("confidence") is not None:
        out["confidence"] = float(data["confidence"])
    return out


def _redact_sensitive(value: GuardrailAutomatedReasoningTranslation) -> dict[str, Any]:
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
    if "untranslated_premises" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list

        out["untranslated_premises"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list._redact_sensitive(
                value["untranslated_premises"]
            )
        )
    if "untranslated_claims" in value:
        import capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list

        out["untranslated_claims"] = (
            capo_bedrock_runtime.types.guardrail_automated_reasoning_input_text_reference_list._redact_sensitive(
                value["untranslated_claims"]
            )
        )
    return out
