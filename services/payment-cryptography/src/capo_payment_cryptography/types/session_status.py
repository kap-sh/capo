"""Generated from Smithy shape ``com.amazonaws.paymentcryptography#SessionStatus``."""

from typing import Literal, TypeAlias, cast

SessionStatus: TypeAlias = Literal[
    "PENDING",
    "APPROVED",
    "FAILED",
    "CANCELLED",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: SessionStatus) -> str:
    return value


def deserialize_aws_json_1_0(data: str) -> SessionStatus:
    return cast(SessionStatus, data)
