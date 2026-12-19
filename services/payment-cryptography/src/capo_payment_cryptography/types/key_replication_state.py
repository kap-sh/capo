"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyReplicationState``."""

from typing import Literal, TypeAlias, cast

"""Defines the replication state of a key"""
KeyReplicationState: TypeAlias = Literal[
    "IN_PROGRESS",
    "DELETE_IN_PROGRESS",
    "FAILED",
    "SYNCHRONIZED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: KeyReplicationState) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> KeyReplicationState:
    return cast(KeyReplicationState, data)
