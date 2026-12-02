"""Generated from Smithy shape ``com.amazonaws.athena#DatabaseAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.database_attributes

DatabaseAttributesList: TypeAlias = list[
    "capo_athena.types.database_attributes.DatabaseAttributes"
]


# --- restJson1 ser/de ---
def serialize_json(value: DatabaseAttributesList) -> list:
    import capo_athena.types.database_attributes

    out: list = []
    for item in value:
        out.append(capo_athena.types.database_attributes.serialize_json(item))
    return out


def deserialize_json(data: list) -> DatabaseAttributesList:
    import capo_athena.types.database_attributes

    out: DatabaseAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.database_attributes.deserialize_json(item))
    return out
