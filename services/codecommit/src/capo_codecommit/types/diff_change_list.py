"""Generated from Smithy shape ``com.amazonaws.codecommit#DiffChangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.diff_change

DiffChangeList: TypeAlias = list["capo_codecommit.types.diff_change.DiffChange"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DiffChangeList:
    import capo_codecommit.types.diff_change

    out: DiffChangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.diff_change._deserialize_aws_json_1_1(item))
    return out
