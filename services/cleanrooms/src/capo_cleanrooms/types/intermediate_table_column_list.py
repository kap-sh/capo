"""Generated from Smithy shape ``com.amazonaws.cleanrooms#IntermediateTableColumnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.intermediate_table_column

IntermediateTableColumnList: TypeAlias = list[
    "capo_cleanrooms.types.intermediate_table_column.IntermediateTableColumn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntermediateTableColumnList) -> list:
    import capo_cleanrooms.types.intermediate_table_column

    out: list = []
    for item in value:
        out.append(
            capo_cleanrooms.types.intermediate_table_column._serialize_json(item)
        )
    return out
