"""Generated from Smithy shape ``com.amazonaws.networkfirewall#ResourceManagedStatus``."""

from typing import Literal, TypeAlias

ResourceManagedStatus: TypeAlias = Literal[
    "MANAGED",
    "ACCOUNT",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ResourceManagedStatus) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceManagedStatus) -> str:
    return value
