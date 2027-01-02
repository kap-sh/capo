"""Generated from Smithy shape ``com.amazonaws.mturk#QualificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mturk.types.qualification

QualificationList: TypeAlias = list["capo_mturk.types.qualification.Qualification"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QualificationList:
    import capo_mturk.types.qualification

    out: QualificationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mturk.types.qualification._deserialize_aws_json_1_1(item))
    return out
