"""Generated from Smithy shape ``com.amazonaws.workspaces#ImageType``."""

from typing import Literal, TypeAlias

ImageType: TypeAlias = Literal[
    "OWNED",
    "SHARED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImageType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ImageType) -> str:
    return value
