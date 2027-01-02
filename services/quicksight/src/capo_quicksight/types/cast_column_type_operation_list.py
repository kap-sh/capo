"""Generated from Smithy shape ``com.amazonaws.quicksight#CastColumnTypeOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.cast_column_type_operation

CastColumnTypeOperationList: TypeAlias = list[
    "capo_quicksight.types.cast_column_type_operation.CastColumnTypeOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CastColumnTypeOperationList) -> list:
    import capo_quicksight.types.cast_column_type_operation

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.cast_column_type_operation._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> CastColumnTypeOperationList:
    import capo_quicksight.types.cast_column_type_operation

    out: CastColumnTypeOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.cast_column_type_operation._deserialize_json(item)
        )
    return out
