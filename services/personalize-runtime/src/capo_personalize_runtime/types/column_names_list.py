"""Generated from Smithy shape ``com.amazonaws.personalizeruntime#ColumnNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize_runtime.types.column_name

ColumnNamesList: TypeAlias = list[
    "capo_personalize_runtime.types.column_name.ColumnName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnNamesList) -> list:
    return list(value)
