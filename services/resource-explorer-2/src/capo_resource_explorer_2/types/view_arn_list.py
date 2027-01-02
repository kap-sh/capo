"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#ViewArnList``."""

from typing import TypeAlias

ViewArnList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: ViewArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ViewArnList:
    return [item for item in data if item is not None]
