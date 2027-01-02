"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerFleetList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_fleet

ContainerFleetList: TypeAlias = list[
    "capo_gamelift.types.container_fleet.ContainerFleet"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerFleetList:
    import capo_gamelift.types.container_fleet

    out: ContainerFleetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.container_fleet._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContainerFleetList:
    import capo_gamelift.types.container_fleet

    out: ContainerFleetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.container_fleet._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ContainerFleetList) -> list[Any]:
    import capo_gamelift.types.container_fleet

    return [
        capo_gamelift.types.container_fleet._redact_sensitive(item) for item in value
    ]
