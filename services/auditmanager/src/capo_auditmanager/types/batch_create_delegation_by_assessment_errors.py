"""Generated from Smithy shape ``com.amazonaws.auditmanager#BatchCreateDelegationByAssessmentErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.batch_create_delegation_by_assessment_error

BatchCreateDelegationByAssessmentErrors: TypeAlias = list[
    "capo_auditmanager.types.batch_create_delegation_by_assessment_error.BatchCreateDelegationByAssessmentError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchCreateDelegationByAssessmentErrors:
    import capo_auditmanager.types.batch_create_delegation_by_assessment_error

    out: BatchCreateDelegationByAssessmentErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_auditmanager.types.batch_create_delegation_by_assessment_error._deserialize_json(
                item
            )
        )
    return out
