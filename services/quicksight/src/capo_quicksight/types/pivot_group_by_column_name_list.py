"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotGroupByColumnNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.column_name

PivotGroupByColumnNameList: TypeAlias = list[
    "capo_quicksight.types.column_name.ColumnName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotGroupByColumnNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PivotGroupByColumnNameList:
    return [item for item in data if item is not None]
