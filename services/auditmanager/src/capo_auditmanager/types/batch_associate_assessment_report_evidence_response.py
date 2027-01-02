"""Generated from Smithy shape ``com.amazonaws.auditmanager#BatchAssociateAssessmentReportEvidenceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_report_evidence_errors
    import capo_auditmanager.types.evidence_ids


class BatchAssociateAssessmentReportEvidenceResponse(TypedDict, closed=True):
    evidence_ids: NotRequired["capo_auditmanager.types.evidence_ids.EvidenceIds"]
    """<p> The list of evidence identifiers. </p>"""
    errors: NotRequired[
        "capo_auditmanager.types.assessment_report_evidence_errors.AssessmentReportEvidenceErrors"
    ]
    """<p> A list of errors that the <code>BatchAssociateAssessmentReportEvidence</code> API returned. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchAssociateAssessmentReportEvidenceResponse:
    out: BatchAssociateAssessmentReportEvidenceResponse = {}  # type: ignore[typeddict-item]
    if data.get("evidenceIds") is not None:
        import capo_auditmanager.types.evidence_ids

        out["evidence_ids"] = capo_auditmanager.types.evidence_ids._deserialize_json(
            data["evidenceIds"]
        )
    if data.get("errors") is not None:
        import capo_auditmanager.types.assessment_report_evidence_errors

        out["errors"] = (
            capo_auditmanager.types.assessment_report_evidence_errors._deserialize_json(
                data["errors"]
            )
        )
    return out
