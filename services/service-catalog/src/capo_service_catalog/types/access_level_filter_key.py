"""Generated from Smithy shape ``com.amazonaws.servicecatalog#AccessLevelFilterKey``."""

from typing import Literal, TypeAlias

AccessLevelFilterKey: TypeAlias = Literal[
    "Account",
    "Role",
    "User",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccessLevelFilterKey) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AccessLevelFilterKey) -> str:
    return value
