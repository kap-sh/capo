"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ColumnDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.column_description

ColumnDescriptions: TypeAlias = list[
    "capo_iottwinmaker.types.column_description.ColumnDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ColumnDescriptions:
    import capo_iottwinmaker.types.column_description

    out: ColumnDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.column_description._deserialize_json(item))
    return out
