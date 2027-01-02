"""Generated from Smithy shape ``com.amazonaws.databrew#SheetIndexList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.sheet_index

SheetIndexList: TypeAlias = list["capo_databrew.types.sheet_index.SheetIndex"]


# --- restJson1 ser/de ---
def _serialize_json(value: SheetIndexList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SheetIndexList:
    return [item for item in data if item is not None]
