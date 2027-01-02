"""Generated from Smithy shape ``com.amazonaws.datazone#ColumnNameList``."""

from typing import TypeAlias

ColumnNameList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ColumnNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ColumnNameList:
    return [item for item in data if item is not None]
