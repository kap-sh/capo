"""Generated from Smithy shape ``com.amazonaws.connect#AttributeIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.data_table_id

AttributeIds: TypeAlias = list["capo_connect.types.data_table_id.DataTableId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeIds) -> list:
    return list(value)
