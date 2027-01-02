"""Generated from Smithy shape ``com.amazonaws.workspaces#ImageComputeType``."""

from typing import Literal, TypeAlias

ImageComputeType: TypeAlias = Literal[
    "BASE",
    "GRAPHICS_G4DN",
    "GRAPHICS_G6",
    "GRAPHICS_G7",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageComputeType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImageComputeType) -> str:
    return value
