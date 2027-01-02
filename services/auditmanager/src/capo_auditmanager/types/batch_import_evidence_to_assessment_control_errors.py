"""Generated from Smithy shape ``com.amazonaws.auditmanager#BatchImportEvidenceToAssessmentControlErrors``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.batch_import_evidence_to_assessment_control_error

BatchImportEvidenceToAssessmentControlErrors: TypeAlias = list[
    "capo_auditmanager.types.batch_import_evidence_to_assessment_control_error.BatchImportEvidenceToAssessmentControlError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchImportEvidenceToAssessmentControlErrors:
    import capo_auditmanager.types.batch_import_evidence_to_assessment_control_error

    out: BatchImportEvidenceToAssessmentControlErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.batch_import_evidence_to_assessment_control_error._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BatchImportEvidenceToAssessmentControlErrors) -> list[Any]:
    import capo_auditmanager.types.batch_import_evidence_to_assessment_control_error

    return [
        capo_auditmanager.types.batch_import_evidence_to_assessment_control_error._redact_sensitive(
            item
        )
        for item in value
    ]
