"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentReportEvidenceErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_report_evidence_error

AssessmentReportEvidenceErrors: TypeAlias = list[
    "capo_auditmanager.types.assessment_report_evidence_error.AssessmentReportEvidenceError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssessmentReportEvidenceErrors:
    import capo_auditmanager.types.assessment_report_evidence_error

    out: AssessmentReportEvidenceErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.assessment_report_evidence_error._deserialize_json(
                item
            )
        )
    return out
