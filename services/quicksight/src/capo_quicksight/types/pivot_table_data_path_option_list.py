"""Generated from Smithy shape ``com.amazonaws.quicksight#PivotTableDataPathOptionList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.pivot_table_data_path_option

PivotTableDataPathOptionList: TypeAlias = list[
    "capo_quicksight.types.pivot_table_data_path_option.PivotTableDataPathOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PivotTableDataPathOptionList) -> list:
    import capo_quicksight.types.pivot_table_data_path_option

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.pivot_table_data_path_option._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> PivotTableDataPathOptionList:
    import capo_quicksight.types.pivot_table_data_path_option

    out: PivotTableDataPathOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.pivot_table_data_path_option._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: PivotTableDataPathOptionList) -> list[Any]:
    import capo_quicksight.types.pivot_table_data_path_option

    return [
        capo_quicksight.types.pivot_table_data_path_option._redact_sensitive(item)
        for item in value
    ]
