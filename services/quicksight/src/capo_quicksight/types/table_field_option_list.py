"""Generated from Smithy shape ``com.amazonaws.quicksight#TableFieldOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.table_field_option

TableFieldOptionList: TypeAlias = list[
    "capo_quicksight.types.table_field_option.TableFieldOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TableFieldOptionList) -> list:
    import capo_quicksight.types.table_field_option

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.table_field_option._serialize_json(item))
    return out


def _deserialize_json(data: list) -> TableFieldOptionList:
    import capo_quicksight.types.table_field_option

    out: TableFieldOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.table_field_option._deserialize_json(item))
    return out
