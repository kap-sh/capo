"""Generated from Smithy shape ``com.amazonaws.connect#DataTableValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_value

DataTableValueList: TypeAlias = list[
    "capo_connect.types.data_table_value.DataTableValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataTableValueList) -> list:
    import capo_connect.types.data_table_value

    out: list = []
    for item in value:
        out.append(capo_connect.types.data_table_value._serialize_json(item))
    return out
