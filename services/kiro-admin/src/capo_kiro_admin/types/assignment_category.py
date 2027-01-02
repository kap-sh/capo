"""Generated from Smithy shape ``com.amazonaws.kiroadmin#AssignmentCategory``."""

from typing import Literal, TypeAlias

"""A category of assignment. - `SUBSCRIPTION` - A user or group subscribed to a Kiro tier. - `CREDIT_POOL` - A user or group in your account's credit pool."""
AssignmentCategory: TypeAlias = Literal[
    "SUBSCRIPTION",
    "CREDIT_POOL",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AssignmentCategory) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AssignmentCategory) -> str:
    return value
