"""Generated from Smithy shape ``com.amazonaws.databrew#SheetNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.sheet_name

SheetNameList: TypeAlias = list["capo_databrew.types.sheet_name.SheetName"]


# --- restJson1 ser/de ---
def _serialize_json(value: SheetNameList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SheetNameList:
    return [item for item in data if item is not None]
