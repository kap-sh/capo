"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#InterfaceTypeEnum``."""

from typing import Literal, TypeAlias

InterfaceTypeEnum: TypeAlias = Literal[
    "interface",
    "efa",
    "efa-only",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InterfaceTypeEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InterfaceTypeEnum) -> str:
    return value
