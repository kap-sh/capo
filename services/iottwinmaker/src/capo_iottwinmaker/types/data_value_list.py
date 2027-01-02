"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DataValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.data_value

DataValueList: TypeAlias = list["capo_iottwinmaker.types.data_value.DataValue"]


# --- restJson1 ser/de ---
def _serialize_json(value: DataValueList) -> list:
    import capo_iottwinmaker.types.data_value

    out: list = []
    for item in value:
        out.append(capo_iottwinmaker.types.data_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> DataValueList:
    import capo_iottwinmaker.types.data_value

    out: DataValueList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iottwinmaker.types.data_value._deserialize_json(item))
    return out
