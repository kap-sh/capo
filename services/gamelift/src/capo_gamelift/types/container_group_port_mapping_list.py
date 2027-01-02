"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerGroupPortMappingList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_group_port_mapping

ContainerGroupPortMappingList: TypeAlias = list[
    "capo_gamelift.types.container_group_port_mapping.ContainerGroupPortMapping"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerGroupPortMappingList:
    import capo_gamelift.types.container_group_port_mapping

    out: ContainerGroupPortMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_group_port_mapping._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContainerGroupPortMappingList:
    import capo_gamelift.types.container_group_port_mapping

    out: ContainerGroupPortMappingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_group_port_mapping._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: ContainerGroupPortMappingList) -> list[Any]:
    import capo_gamelift.types.container_group_port_mapping

    return [
        capo_gamelift.types.container_group_port_mapping._redact_sensitive(item)
        for item in value
    ]
