"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ProviderType``."""

from typing import Literal, TypeAlias, cast

ProviderType: TypeAlias = Literal[
    "OIDC",
    "IAM_IDENTITY_CENTER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ProviderType:
    return cast(ProviderType, data)
