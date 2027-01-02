"""Generated from Smithy shape ``com.amazonaws.connect#DataTableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table

DataTableList: TypeAlias = list["capo_connect.types.data_table.DataTable"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataTableList:
    import capo_connect.types.data_table

    out: DataTableList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.data_table._deserialize_json(item))
    return out
