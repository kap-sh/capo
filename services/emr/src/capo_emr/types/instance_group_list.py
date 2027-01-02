"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_group

InstanceGroupList: TypeAlias = list["capo_emr.types.instance_group.InstanceGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceGroupList:
    import capo_emr.types.instance_group

    out: InstanceGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.instance_group._deserialize_aws_json_1_1(item))
    return out
