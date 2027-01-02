"""Generated from Smithy shape ``com.amazonaws.gamelift#SupportContainerDefinitionInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.support_container_definition_input

SupportContainerDefinitionInputList: TypeAlias = list[
    "capo_gamelift.types.support_container_definition_input.SupportContainerDefinitionInput"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SupportContainerDefinitionInputList) -> list:
    import capo_gamelift.types.support_container_definition_input

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.support_container_definition_input._serialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SupportContainerDefinitionInputList) -> list:
    import capo_gamelift.types.support_container_definition_input

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.support_container_definition_input._serialize_cbor(item)
        )
    return out


def _redact_sensitive(value: SupportContainerDefinitionInputList) -> list[Any]:
    import capo_gamelift.types.support_container_definition_input

    return [
        capo_gamelift.types.support_container_definition_input._redact_sensitive(item)
        for item in value
    ]
