"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentReportEvidenceError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.error_code
    import capo_auditmanager.types.error_message
    import capo_auditmanager.types.uuid


class AssessmentReportEvidenceError(TypedDict, closed=True):
    evidence_id: NotRequired["capo_auditmanager.types.uuid.UUID"]
    """<p> The identifier for the evidence. </p>"""
    error_code: NotRequired["capo_auditmanager.types.error_code.ErrorCode"]
    """<p> The error code that was returned. </p>"""
    error_message: NotRequired["capo_auditmanager.types.error_message.ErrorMessage"]
    """<p> The error message that was returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentReportEvidenceError:
    out: AssessmentReportEvidenceError = {}  # type: ignore[typeddict-item]
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
