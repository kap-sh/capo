"""Generated from Smithy shape ``com.amazonaws.securityir#CustomerType``."""

from typing import Literal, TypeAlias, cast

CustomerType: TypeAlias = Literal[
    "Standalone",
    "Organization",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CustomerType:
    return cast(CustomerType, data)
