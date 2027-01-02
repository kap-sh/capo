"""Generated from Smithy shape ``com.amazonaws.athena#DatabaseAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.database_attributes

DatabaseAttributesList: TypeAlias = list[
    "capo_athena.types.database_attributes.DatabaseAttributes"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DatabaseAttributesList) -> list:
    import capo_athena.types.database_attributes

    out: list = []
    for item in value:
        out.append(capo_athena.types.database_attributes._serialize_json(item))
    return out
