"""Generated from Smithy shape ``com.amazonaws.kiroadmin#BatchDescribeErrorCode``."""

from typing import Literal, TypeAlias, cast

"""Why a user or group ID in a batch describe request wasn't described."""
BatchDescribeErrorCode: TypeAlias = Literal[
    "NOT_FOUND",
    "INTERNAL_FAILURE",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BatchDescribeErrorCode:
    return cast(BatchDescribeErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> BatchDescribeErrorCode:
    return cast(BatchDescribeErrorCode, data)
