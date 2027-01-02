"""Generated from Smithy shape ``com.amazonaws.mpa#IdentitySourceType``."""

from typing import Literal, TypeAlias, cast

IdentitySourceType: TypeAlias = Literal["IAM_IDENTITY_CENTER",]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> IdentitySourceType:
    return cast(IdentitySourceType, data)
