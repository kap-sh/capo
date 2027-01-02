"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.assessment_target

AssessmentTargetList: TypeAlias = list[
    "capo_inspector.types.assessment_target.AssessmentTarget"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentTargetList:
    import capo_inspector.types.assessment_target

    out: AssessmentTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.assessment_target._deserialize_aws_json_1_1(item)
        )
    return out
