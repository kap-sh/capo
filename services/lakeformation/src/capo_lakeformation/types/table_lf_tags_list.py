"""Generated from Smithy shape ``com.amazonaws.lakeformation#TableLFTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.tagged_table

TableLFTagsList: TypeAlias = list["capo_lakeformation.types.tagged_table.TaggedTable"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TableLFTagsList:
    import capo_lakeformation.types.tagged_table

    out: TableLFTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.tagged_table._deserialize_json(item))
    return out
