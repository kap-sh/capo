"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#NestedVirtualizationEnum``."""

from typing import Literal, TypeAlias

NestedVirtualizationEnum: TypeAlias = Literal[
    "enabled",
    "disabled",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NestedVirtualizationEnum) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: NestedVirtualizationEnum) -> str:
    return value
