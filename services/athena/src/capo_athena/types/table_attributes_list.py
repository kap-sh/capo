"""Generated from Smithy shape ``com.amazonaws.athena#TableAttributesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.table_attributes

TableAttributesList: TypeAlias = list[
    "capo_athena.types.table_attributes.TableAttributes"
]


# --- restJson1 ser/de ---
def serialize_json(value: TableAttributesList) -> list:
    import capo_athena.types.table_attributes

    out: list = []
    for item in value:
        out.append(capo_athena.types.table_attributes.serialize_json(item))
    return out


def deserialize_json(data: list) -> TableAttributesList:
    import capo_athena.types.table_attributes

    out: TableAttributesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.table_attributes.deserialize_json(item))
    return out
