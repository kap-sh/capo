"""Generated from Smithy shape ``com.amazonaws.gamelift#ContainerGroupDefinitionRemoveAttribute``."""

from typing import Literal, TypeAlias

ContainerGroupDefinitionRemoveAttribute: TypeAlias = Literal["TOTAL_VCPU_LIMIT",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainerGroupDefinitionRemoveAttribute) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainerGroupDefinitionRemoveAttribute) -> str:
    return value
