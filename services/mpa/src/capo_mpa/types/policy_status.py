"""Generated from Smithy shape ``com.amazonaws.mpa#PolicyStatus``."""

from typing import Literal, TypeAlias, cast

PolicyStatus: TypeAlias = Literal[
    "ATTACHABLE",
    "DEPRECATED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> PolicyStatus:
    return cast(PolicyStatus, data)
