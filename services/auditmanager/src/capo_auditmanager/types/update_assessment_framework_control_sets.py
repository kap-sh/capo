"""Generated from Smithy shape ``com.amazonaws.auditmanager#UpdateAssessmentFrameworkControlSets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.update_assessment_framework_control_set

UpdateAssessmentFrameworkControlSets: TypeAlias = list[
    "capo_auditmanager.types.update_assessment_framework_control_set.UpdateAssessmentFrameworkControlSet"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateAssessmentFrameworkControlSets) -> list:
    import capo_auditmanager.types.update_assessment_framework_control_set

    out: list = []
    for item in value:
        out.append(
            capo_auditmanager.types.update_assessment_framework_control_set._serialize_json(
                item
            )
        )
    return out
