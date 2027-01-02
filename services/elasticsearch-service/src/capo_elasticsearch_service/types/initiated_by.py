"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#InitiatedBy``."""

from typing import Literal, TypeAlias, cast

InitiatedBy: TypeAlias = Literal[
    "CUSTOMER",
    "SERVICE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> InitiatedBy:
    return cast(InitiatedBy, data)
