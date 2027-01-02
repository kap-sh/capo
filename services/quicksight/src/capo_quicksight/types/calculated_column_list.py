"""Generated from Smithy shape ``com.amazonaws.quicksight#CalculatedColumnList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.calculated_column

CalculatedColumnList: TypeAlias = list[
    "capo_quicksight.types.calculated_column.CalculatedColumn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CalculatedColumnList) -> list:
    import capo_quicksight.types.calculated_column

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.calculated_column._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CalculatedColumnList:
    import capo_quicksight.types.calculated_column

    out: CalculatedColumnList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.calculated_column._deserialize_json(item))
    return out


def _redact_sensitive(value: CalculatedColumnList) -> list[Any]:
    import capo_quicksight.types.calculated_column

    return [
        capo_quicksight.types.calculated_column._redact_sensitive(item)
        for item in value
    ]
