"""Generated from Smithy shape ``com.amazonaws.servicecatalog#StackSetOperationType``."""

from typing import Literal, TypeAlias

StackSetOperationType: TypeAlias = Literal[
    "CREATE",
    "UPDATE",
    "DELETE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StackSetOperationType) -> str:
    return value


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StackSetOperationType) -> str:
    return value
