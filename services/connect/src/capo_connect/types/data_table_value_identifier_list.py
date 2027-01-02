"""Generated from Smithy shape ``com.amazonaws.connect#DataTableValueIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_value_identifier

DataTableValueIdentifierList: TypeAlias = list[
    "capo_connect.types.data_table_value_identifier.DataTableValueIdentifier"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableValueIdentifierList) -> list:
    import capo_connect.types.data_table_value_identifier

    out: list = []
    for item in value:
        out.append(capo_connect.types.data_table_value_identifier._serialize_json(item))
    return out
