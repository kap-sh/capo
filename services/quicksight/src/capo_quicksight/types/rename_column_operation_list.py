"""Generated from Smithy shape ``com.amazonaws.quicksight#RenameColumnOperationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.rename_column_operation

RenameColumnOperationList: TypeAlias = list[
    "capo_quicksight.types.rename_column_operation.RenameColumnOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RenameColumnOperationList) -> list:
    import capo_quicksight.types.rename_column_operation

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.rename_column_operation._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RenameColumnOperationList:
    import capo_quicksight.types.rename_column_operation

    out: RenameColumnOperationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.rename_column_operation._deserialize_json(item)
        )
    return out
