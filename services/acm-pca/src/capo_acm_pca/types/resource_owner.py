"""Generated from Smithy shape ``com.amazonaws.acmpca#ResourceOwner``."""

from typing import Literal, TypeAlias

ResourceOwner: TypeAlias = Literal[
    "SELF",
    "OTHER_ACCOUNTS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceOwner) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceOwner) -> str:
    return value
