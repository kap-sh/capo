"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#ResourceTypeEnum``."""

from typing import Literal, TypeAlias

ResourceTypeEnum: TypeAlias = Literal[
    "instance",
    "volume",
    "spot-instances-request",
    "network-interface",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceTypeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceTypeEnum) -> str:
    return value
