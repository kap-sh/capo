"""Generated from Smithy shape ``com.amazonaws.ssm#PatchFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_filter

PatchFilterList: TypeAlias = list["capo_ssm.types.patch_filter.PatchFilter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PatchFilterList) -> list:
    import capo_ssm.types.patch_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.patch_filter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> PatchFilterList:
    import capo_ssm.types.patch_filter

    out: PatchFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.patch_filter._deserialize_aws_json_1_1(item))
    return out
