"""Generated from Smithy shape ``com.amazonaws.glue#HudiTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.hudi_target

HudiTargetList: TypeAlias = list["capo_glue.types.hudi_target.HudiTarget"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HudiTargetList) -> list:
    import capo_glue.types.hudi_target

    out: list = []
    for item in value:
        out.append(capo_glue.types.hudi_target._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> HudiTargetList:
    import capo_glue.types.hudi_target

    out: HudiTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.hudi_target._deserialize_aws_json_1_1(item))
    return out
