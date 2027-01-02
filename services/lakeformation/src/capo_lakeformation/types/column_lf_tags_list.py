"""Generated from Smithy shape ``com.amazonaws.lakeformation#ColumnLFTagsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.column_lf_tag

ColumnLFTagsList: TypeAlias = list["capo_lakeformation.types.column_lf_tag.ColumnLFTag"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnLFTagsList:
    import capo_lakeformation.types.column_lf_tag

    out: ColumnLFTagsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.column_lf_tag._deserialize_json(item))
    return out
