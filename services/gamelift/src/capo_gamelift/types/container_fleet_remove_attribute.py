"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerFleetRemoveAttribute``."""

from typing import Literal, TypeAlias

ContainerFleetRemoveAttribute: TypeAlias = Literal[
    "PER_INSTANCE_CONTAINER_GROUP_DEFINITION",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerFleetRemoveAttribute) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerFleetRemoveAttribute) -> str:
    return value
