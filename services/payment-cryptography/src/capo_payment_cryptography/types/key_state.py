"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#KeyState``."""

from typing import Literal, TypeAlias, cast

"""Defines the state of a key"""
KeyState: TypeAlias = Literal[
    "CREATE_IN_PROGRESS",
    "CREATE_COMPLETE",
    "DELETE_PENDING",
    "DELETE_COMPLETE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: KeyState) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> KeyState:
    return cast(KeyState, data)
