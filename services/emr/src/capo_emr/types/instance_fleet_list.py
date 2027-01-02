"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.instance_fleet

InstanceFleetList: TypeAlias = list["capo_emr.types.instance_fleet.InstanceFleet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceFleetList:
    import capo_emr.types.instance_fleet

    out: InstanceFleetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.instance_fleet._deserialize_aws_json_1_1(item))
    return out
