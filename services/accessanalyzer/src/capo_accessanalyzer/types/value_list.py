"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ValueList``."""

from typing import TypeAlias

ValueList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ValueList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ValueList:
    return [item for item in data if item is not None]
