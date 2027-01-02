"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerGroupDefinitionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.container_group_definition

ContainerGroupDefinitionList: TypeAlias = list[
    "capo_gamelift.types.container_group_definition.ContainerGroupDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ContainerGroupDefinitionList:
    import capo_gamelift.types.container_group_definition

    out: ContainerGroupDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_group_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ContainerGroupDefinitionList:
    import capo_gamelift.types.container_group_definition

    out: ContainerGroupDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.container_group_definition._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: ContainerGroupDefinitionList) -> list[Any]:
    import capo_gamelift.types.container_group_definition

    return [
        capo_gamelift.types.container_group_definition._redact_sensitive(item)
        for item in value
    ]
