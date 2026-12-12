"""Generated from Smithy shape ``com.amazonaws.mailmanager#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

ValidationExceptionReason: TypeAlias = Literal[
    "SECRET_NOT_FOUND",
    "CANNOT_ACCESS_SECRET",
    "CANNOT_DECRYPT_SECRET",
    "SECRET_HAS_INCORRECT_FORMAT",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ValidationExceptionReason) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ValidationExceptionReason) -> str:
    return value


def deserialize_cbor(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
