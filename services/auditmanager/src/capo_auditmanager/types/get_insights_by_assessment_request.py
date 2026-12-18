"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetInsightsByAssessmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid


class GetInsightsByAssessmentRequest(TypedDict, closed=True):
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p>The unique identifier for the assessment. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetInsightsByAssessmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetInsightsByAssessmentRequest:
    out: GetInsightsByAssessmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    else:
        out["assessment_id"] = ""
    return out
