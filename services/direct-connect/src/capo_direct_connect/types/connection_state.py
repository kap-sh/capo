"""Generated from Smithy shape ``com.amazonaws.directconnect#ConnectionState``."""

from typing import Literal, TypeAlias, cast

ConnectionState: TypeAlias = Literal[
    "ordering",
    "requested",
    "pending",
    "available",
    "down",
    "deleting",
    "deleted",
    "rejected",
    "unknown",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ConnectionState:
    return cast(ConnectionState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ConnectionState:
    return cast(ConnectionState, data)
