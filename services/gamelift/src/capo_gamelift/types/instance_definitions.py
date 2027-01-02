"""Generated from Smithy shape ``com.amazonaws.gamelift#InstanceDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.instance_definition

InstanceDefinitions: TypeAlias = list[
    "capo_gamelift.types.instance_definition.InstanceDefinition"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceDefinitions) -> list:
    import capo_gamelift.types.instance_definition

    out: list = []
    for item in value:
        out.append(
            capo_gamelift.types.instance_definition._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> InstanceDefinitions:
    import capo_gamelift.types.instance_definition

    out: InstanceDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.instance_definition._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceDefinitions) -> list:
    import capo_gamelift.types.instance_definition

    out: list = []
    for item in value:
        out.append(capo_gamelift.types.instance_definition._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> InstanceDefinitions:
    import capo_gamelift.types.instance_definition

    out: InstanceDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.instance_definition._deserialize_cbor(item))
    return out
