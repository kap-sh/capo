"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerPortRangeList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_port_range

ContainerPortRangeList: TypeAlias = list[
    "capo_gamelift.types.container_port_range.ContainerPortRange"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerPortRangeList) -> list:
    import capo_gamelift.types.container_port_range

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.container_port_range._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ContainerPortRangeList:
    import capo_gamelift.types.container_port_range

    out: ContainerPortRangeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_port_range._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerPortRangeList) -> list:
    import capo_gamelift.types.container_port_range

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.container_port_range._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ContainerPortRangeList:
    import capo_gamelift.types.container_port_range

    out: ContainerPortRangeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.container_port_range._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ContainerPortRangeList) -> list[Any]:
    import capo_gamelift.types.container_port_range

    return [
        capo_gamelift.types.container_port_range._redact_sensitive(item)
        for item in value
    ]
