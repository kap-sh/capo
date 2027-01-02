"""Generated from Smithy shape ``com.amazonaws.gamelift#FleetCapacityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.fleet_capacity

FleetCapacityList: TypeAlias = list["capo_gamelift.types.fleet_capacity.FleetCapacity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetCapacityList:
    import capo_gamelift.types.fleet_capacity

    out: FleetCapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_capacity._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FleetCapacityList:
    import capo_gamelift.types.fleet_capacity

    out: FleetCapacityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_capacity._deserialize_cbor(item))
    return out
