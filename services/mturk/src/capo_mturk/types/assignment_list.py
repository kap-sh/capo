"""Generated from Smithy shape ``com.amazonaws.mturk#AssignmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.assignment

AssignmentList: TypeAlias = list["capo_mturk.types.assignment.Assignment"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssignmentList:
    import capo_mturk.types.assignment

    out: AssignmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mturk.types.assignment._deserialize_aws_json_1_1(item))
    return out
