"""Generated from Smithy shape ``com.amazonaws.codecommit#DifferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.difference

DifferenceList: TypeAlias = list["capo_codecommit.types.difference.Difference"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DifferenceList:
    import capo_codecommit.types.difference

    out: DifferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.difference._deserialize_aws_json_1_1(item))
    return out
