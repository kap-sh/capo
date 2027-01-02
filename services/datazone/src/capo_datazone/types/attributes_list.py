"""Generated from Smithy shape ``com.amazonaws.datazone#AttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.attribute_identifier

AttributesList: TypeAlias = list[
    "capo_datazone.types.attribute_identifier.AttributeIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributesList) -> list:
    return list(value)
