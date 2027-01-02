"""Generated from Smithy shape ``com.amazonaws.gamelift#FleetAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.fleet_attributes

FleetAttributesList: TypeAlias = list[
    "capo_gamelift.types.fleet_attributes.FleetAttributes"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FleetAttributesList:
    import capo_gamelift.types.fleet_attributes

    out: FleetAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_attributes._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> FleetAttributesList:
    import capo_gamelift.types.fleet_attributes

    out: FleetAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.fleet_attributes._deserialize_cbor(item))
    return out
