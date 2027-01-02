"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentTemplateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.assessment_template

AssessmentTemplateList: TypeAlias = list[
    "capo_inspector.types.assessment_template.AssessmentTemplate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentTemplateList:
    import capo_inspector.types.assessment_template

    out: AssessmentTemplateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.assessment_template._deserialize_aws_json_1_1(item)
        )
    return out
