"""Generated from Smithy shape ``com.amazonaws.amplifygen3#OwnershipVerificationStatus``."""

from typing import Literal, TypeAlias, cast

OwnershipVerificationStatus: TypeAlias = Literal[
    "PENDING_VERIFICATION",
    "VERIFIED",
    "FAILED",
]


# --- restJson1 ser/de ---
def serialize_json(value: OwnershipVerificationStatus) -> str:
    return value


def deserialize_json(data: str) -> OwnershipVerificationStatus:
    return cast(OwnershipVerificationStatus, data)
