"""Generated from Smithy shape ``com.amazonaws.resourcegroupstaggingapi#ErrorCode``."""

from typing import Literal, TypeAlias, cast

ErrorCode: TypeAlias = Literal[
    "InternalServiceException",
    "InvalidParameterException",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ErrorCode:
    return cast(ErrorCode, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ErrorCode:
    return cast(ErrorCode, data)
