"""Generated from Smithy shape ``com.amazonaws.gamelift#SupportContainerDefinitionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.support_container_definition

SupportContainerDefinitionList: TypeAlias = list[
    "capo_gamelift.types.support_container_definition.SupportContainerDefinition"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SupportContainerDefinitionList:
    import capo_gamelift.types.support_container_definition

    out: SupportContainerDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.support_container_definition._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SupportContainerDefinitionList:
    import capo_gamelift.types.support_container_definition

    out: SupportContainerDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.support_container_definition._deserialize_cbor(item)
        )
    return out


def _redact_sensitive(value: SupportContainerDefinitionList) -> list[Any]:
    import capo_gamelift.types.support_container_definition

    return [
        capo_gamelift.types.support_container_definition._redact_sensitive(item)
        for item in value
    ]
