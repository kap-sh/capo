"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_group_detail

InstanceGroupDetailList: TypeAlias = list[
    "capo_emr.types.instance_group_detail.InstanceGroupDetail"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceGroupDetailList:
    import capo_emr.types.instance_group_detail

    out: InstanceGroupDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.instance_group_detail._deserialize_aws_json_1_1(item))
    return out
