"""Generated from Smithy shape ``com.amazonaws.quicksight#TransposedTableOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.transposed_table_option

TransposedTableOptionList: TypeAlias = list[
    "capo_quicksight.types.transposed_table_option.TransposedTableOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TransposedTableOptionList) -> list:
    import capo_quicksight.types.transposed_table_option

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.transposed_table_option._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TransposedTableOptionList:
    import capo_quicksight.types.transposed_table_option

    out: TransposedTableOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.transposed_table_option._deserialize_json(item)
        )
    return out
