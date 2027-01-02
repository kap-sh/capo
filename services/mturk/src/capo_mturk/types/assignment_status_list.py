"""Generated from Smithy shape ``com.amazonaws.mturk#AssignmentStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.assignment_status

AssignmentStatusList: TypeAlias = list[
    "capo_mturk.types.assignment_status.AssignmentStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssignmentStatusList) -> list:
    import capo_mturk.types.assignment_status

    out: list = []
    for item in value:
        out.append(capo_mturk.types.assignment_status._serialize_aws_json_1_1(item))
    return out
