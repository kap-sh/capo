"""Generated from Smithy shape ``com.amazonaws.evs#InstanceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_evs.types.instance_type

InstanceTypeList: TypeAlias = list["capo_evs.types.instance_type.InstanceType"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> InstanceTypeList:
    import capo_evs.types.instance_type

    out: InstanceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_evs.types.instance_type._deserialize_aws_json_1_0(item))
    return out
