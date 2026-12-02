"""Generated from Smithy shape ``com.amazonaws.payments#BatchErrorCode``."""

from typing import Literal, TypeAlias, cast

BatchErrorCode: TypeAlias = Literal[
    "NOT_FOUND",
    "INTERNAL_ERROR",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BatchErrorCode) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> BatchErrorCode:
    return cast(BatchErrorCode, data)
