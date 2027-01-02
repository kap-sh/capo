"""Generated from Smithy shape ``com.amazonaws.ssm#PatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch

PatchList: TypeAlias = list["capo_ssm.types.patch.Patch"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PatchList:
    import capo_ssm.types.patch

    out: PatchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.patch._deserialize_aws_json_1_1(item))
    return out
