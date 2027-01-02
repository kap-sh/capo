"""Generated from Smithy shape ``com.amazonaws.quicksight#OperandList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.identifier

OperandList: TypeAlias = list["capo_quicksight.types.identifier.Identifier"]


# --- restJson1 ser/de ---
def _serialize_json(value: OperandList) -> list:
    import capo_quicksight.types.identifier

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.identifier._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OperandList:
    import capo_quicksight.types.identifier

    out: OperandList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.identifier._deserialize_json(item))
    return out
