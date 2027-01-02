"""Generated from Smithy shape ``com.amazonaws.gamelift#FleetUtilizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.fleet_utilization

FleetUtilizationList: TypeAlias = list[
    "capo_gamelift.types.fleet_utilization.FleetUtilization"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetUtilizationList:
    import capo_gamelift.types.fleet_utilization

    out: FleetUtilizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.fleet_utilization._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FleetUtilizationList:
    import capo_gamelift.types.fleet_utilization

    out: FleetUtilizationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_utilization._deserialize_cbor(item))
    return out
