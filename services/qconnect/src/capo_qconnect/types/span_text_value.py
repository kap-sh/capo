"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanTextValue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_guardrail_assessment
    import capo_qconnect.types.non_empty_sensitive_string
    import capo_qconnect.types.span_citation_list


class SpanTextValue(TypedDict, closed=True):
    value: "capo_qconnect.types.non_empty_sensitive_string.NonEmptySensitiveString"
    """<p>String content of the message text</p>"""
    citations: NotRequired["capo_qconnect.types.span_citation_list.SpanCitationList"]
    """<p>The citations associated with the span text.</p>"""
    ai_guardrail_assessment: NotRequired[
        "capo_qconnect.types.ai_guardrail_assessment.AIGuardrailAssessment"
    ]
    """<p>The AI Guardrail assessment for the span text.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpanTextValue:
    out: SpanTextValue = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("citations") is not None:
        import capo_qconnect.types.span_citation_list

        out["citations"] = capo_qconnect.types.span_citation_list._deserialize_json(
            data["citations"]
        )
    if data.get("aiGuardrailAssessment") is not None:
        import capo_qconnect.types.ai_guardrail_assessment

        out["ai_guardrail_assessment"] = (
            capo_qconnect.types.ai_guardrail_assessment._deserialize_json(
                data["aiGuardrailAssessment"]
            )
        )
    return out


def _redact_sensitive(value: SpanTextValue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        out["value"] = "*** Sensitive Data Redacted ***"
    if "citations" in value:
        import capo_qconnect.types.span_citation_list

        out["citations"] = capo_qconnect.types.span_citation_list._redact_sensitive(
            value["citations"]
        )
    return out
