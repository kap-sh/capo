"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ValidationExceptionReason``."""

from typing import Literal, TypeAlias, cast

"""Possible reasons a request failed validation."""
ValidationExceptionReason: TypeAlias = Literal[
    "UnknownOperation",
    "FieldValidationFailed",
    "Other",
    "ExceededResourceLimit",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ValidationExceptionReason:
    return cast(ValidationExceptionReason, data)
