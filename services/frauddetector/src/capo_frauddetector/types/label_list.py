"""Generated from Smithy shape ``com.amazonaws.frauddetector#labelList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.label

labelList: TypeAlias = list["capo_frauddetector.types.label.Label"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> labelList:
    import capo_frauddetector.types.label

    out: labelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.label._deserialize_aws_json_1_1(item))
    return out
