"""Generated from Smithy shape ``com.amazonaws.qconnect#ToolExampleList``."""

from typing import TypeAlias

ToolExampleList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ToolExampleList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ToolExampleList:
    return [item for item in data if item is not None]
