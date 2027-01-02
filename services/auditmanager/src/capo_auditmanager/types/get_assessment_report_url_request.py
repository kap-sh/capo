"""Generated from Smithy shape ``com.amazonaws.auditmanager#GetAssessmentReportUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid


class GetAssessmentReportUrlRequest(TypedDict, closed=True):
    assessment_report_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the assessment report. </p>"""
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the assessment. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetAssessmentReportUrlRequest) -> dict:
    out: dict = {}
    return out
