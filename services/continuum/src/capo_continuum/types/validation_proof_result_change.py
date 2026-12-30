"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofResultChange``."""

from typing import Literal, TypeAlias, cast

ValidationProofResultChange: TypeAlias = Literal[
    "CREATED",
    "MODIFIED",
    "DELETED",
    "UNCHANGED",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> ValidationProofResultChange:
    return cast(ValidationProofResultChange, data)
