"""Generated from Smithy shape ``com.amazonaws.auditmanager#CreateAssessmentFrameworkControls``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auditmanager.types.create_assessment_framework_control

CreateAssessmentFrameworkControls: TypeAlias = list[
    "capo_auditmanager.types.create_assessment_framework_control.CreateAssessmentFrameworkControl"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAssessmentFrameworkControls) -> list:
    import capo_auditmanager.types.create_assessment_framework_control

    out: list = []
    for item in value:
        out.append(
            capo_auditmanager.types.create_assessment_framework_control._serialize_json(
                item
            )
        )
    return out
