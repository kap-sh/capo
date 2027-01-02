"""Generated from Smithy shape ``com.amazonaws.workspaces#OSVersion``."""

from typing import Literal, TypeAlias

OSVersion: TypeAlias = Literal[
    "Windows_10",
    "Windows_11",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OSVersion) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OSVersion) -> str:
    return value
