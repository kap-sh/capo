"""Generated from Smithy shape ``com.amazonaws.connect#ReferenceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.reference_type

ReferenceTypes: TypeAlias = list["capo_connect.types.reference_type.ReferenceType"]


# --- restJson1 ser/de ---
def _serialize_json(value: ReferenceTypes) -> list:
    import capo_connect.types.reference_type

    out: list = []
    for item in value:
        out.append(capo_connect.types.reference_type._serialize_json(item))
    return out
