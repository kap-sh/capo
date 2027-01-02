"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AssessmentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.assessment_status

AssessmentStatusList: TypeAlias = list[
    "capo_resiliencehubv2.types.assessment_status.AssessmentStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssessmentStatusList) -> list:
    import capo_resiliencehubv2.types.assessment_status

    out: list = []
    for item in value:
        out.append(capo_resiliencehubv2.types.assessment_status._serialize_json(item))
    return out
