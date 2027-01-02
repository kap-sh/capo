"""Generated from Smithy shape ``com.amazonaws.gamelift#FleetDeployments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.fleet_deployment

FleetDeployments: TypeAlias = list[
    "capo_gamelift.types.fleet_deployment.FleetDeployment"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetDeployments:
    import capo_gamelift.types.fleet_deployment

    out: FleetDeployments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_deployment._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FleetDeployments:
    import capo_gamelift.types.fleet_deployment

    out: FleetDeployments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_deployment._deserialize_cbor(item))
    return out
