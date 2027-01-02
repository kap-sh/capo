"""Generated from Smithy shape ``com.amazonaws.mturk#QualificationRequirementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.qualification_requirement

QualificationRequirementList: TypeAlias = list[
    "capo_mturk.types.qualification_requirement.QualificationRequirement"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QualificationRequirementList) -> list:
    import capo_mturk.types.qualification_requirement

    out: list = []
    for item in value:
        out.append(
            capo_mturk.types.qualification_requirement._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> QualificationRequirementList:
    import capo_mturk.types.qualification_requirement

    out: QualificationRequirementList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mturk.types.qualification_requirement._deserialize_aws_json_1_1(item)
        )
    return out
