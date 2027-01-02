"""Generated from Smithy shape ``com.amazonaws.iot#DomainType``."""

from typing import Literal, TypeAlias, cast

DomainType: TypeAlias = Literal[
    "ENDPOINT",
    "AWS_MANAGED",
    "CUSTOMER_MANAGED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DomainType:
    return cast(DomainType, data)
