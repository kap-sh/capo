"""Generated from Smithy shape ``com.amazonaws.datazone#UserType``."""

from typing import Literal, TypeAlias

UserType: TypeAlias = Literal[
    "IAM_USER",
    "IAM_ROLE",
    "SSO_USER",
    "IAM_ROLE_SESSION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserType) -> str:
    return value
