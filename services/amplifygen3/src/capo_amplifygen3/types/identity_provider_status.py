"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IdentityProviderStatus``."""

from typing import Literal, TypeAlias, cast

IdentityProviderStatus: TypeAlias = Literal[
    "ACTIVE",
    "UPDATING",
    "ROLLED_BACK",
]


# --- restJson1 ser/de ---
def serialize_json(value: IdentityProviderStatus) -> str:
    return value


def deserialize_json(data: str) -> IdentityProviderStatus:
    return cast(IdentityProviderStatus, data)
