"""Generated from Smithy shape ``com.amazonaws.auditmanager#AssessmentEvidenceFolders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.assessment_evidence_folder

AssessmentEvidenceFolders: TypeAlias = list[
    "capo_auditmanager.types.assessment_evidence_folder.AssessmentEvidenceFolder"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssessmentEvidenceFolders:
    import capo_auditmanager.types.assessment_evidence_folder

    out: AssessmentEvidenceFolders = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.assessment_evidence_folder._deserialize_json(item)
        )
    return out
