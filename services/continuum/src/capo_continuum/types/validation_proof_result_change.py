"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofResultChange``."""

from typing import Literal, TypeAlias, cast

ValidationProofResultChange: TypeAlias = Literal[
    "CREATED",
    "MODIFIED",
    "DELETED",
    "UNCHANGED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofResultChange) -> str:
    return value


def deserialize_json(data: str) -> ValidationProofResultChange:
    return cast(ValidationProofResultChange, data)
