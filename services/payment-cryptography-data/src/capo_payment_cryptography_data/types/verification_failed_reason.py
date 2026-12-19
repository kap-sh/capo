"""Generated from Smithy shape ``com.amazonaws.paymentcryptographydata#VerificationFailedReason``."""

from typing import Literal, TypeAlias, cast

VerificationFailedReason: TypeAlias = Literal[
    "INVALID_MAC",
    "INVALID_PIN",
    "INVALID_VALIDATION_DATA",
    "INVALID_AUTH_REQUEST_CRYPTOGRAM",
]


# --- restJson1 ser/de ---
def serialize_json(value: VerificationFailedReason) -> str:
    return value


def deserialize_json(data: str) -> VerificationFailedReason:
    return cast(VerificationFailedReason, data)
