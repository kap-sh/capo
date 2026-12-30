"""Generated from Smithy shape ``com.amazonaws.qconnect#SpanGuardrailAssessmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.span_guardrail_assessment

SpanGuardrailAssessmentList: TypeAlias = list[
    "capo_qconnect.types.span_guardrail_assessment.SpanGuardrailAssessment"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> SpanGuardrailAssessmentList:
    import capo_qconnect.types.span_guardrail_assessment

    out: SpanGuardrailAssessmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.span_guardrail_assessment.deserialize_json(item))
    return out
