"""Generated from Smithy shape ``com.amazonaws.auditmanager#BatchDisassociateAssessmentReportEvidenceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.evidence_ids
    import capo_auditmanager.types.uuid


class BatchDisassociateAssessmentReportEvidenceRequest(TypedDict, closed=True):
    assessment_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The identifier for the assessment. </p>"""
    evidence_folder_id: "capo_auditmanager.types.uuid.UUID"
    """<p> The identifier for the folder that the evidence is stored in. </p>"""
    evidence_ids: "capo_auditmanager.types.evidence_ids.EvidenceIds"
    """<p> The list of evidence identifiers. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDisassociateAssessmentReportEvidenceRequest) -> dict:
    out: dict = {}
    out["evidenceFolderId"] = value["evidence_folder_id"]
    import capo_auditmanager.types.evidence_ids

    out["evidenceIds"] = capo_auditmanager.types.evidence_ids._serialize_json(
        value["evidence_ids"]
    )
    return out
