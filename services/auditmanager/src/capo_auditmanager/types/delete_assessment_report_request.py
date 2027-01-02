"""Generated from Smithy shape ``com.amazonaws.auditmanager#DeleteAssessmentReportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid


class DeleteAssessmentReportRequest(TypedDict, closed=True):
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the assessment. </p>"""
    assessment_report_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the assessment report. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAssessmentReportRequest) -> dict:
    out: dict = {}
    return out
