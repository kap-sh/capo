"""Generated from Smithy shape ``com.amazonaws.auditmanager#DisassociateAssessmentReportEvidenceFolderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.uuid


class DisassociateAssessmentReportEvidenceFolderRequest(TypedDict, closed=True):
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the assessment. </p>"""
    evidence_folder_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The unique identifier for the folder that the evidence is stored in. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisassociateAssessmentReportEvidenceFolderRequest) -> dict:
    out: dict = {}
    out["evidenceFolderId"] = value["evidence_folder_id"]
    return out
